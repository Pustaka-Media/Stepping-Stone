<h1>Reliability Assessment: LOLE dan EENS</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Loss of Load Expectation (LOLE); Expected Energy Not Served (EENS); adequacy assessment; Monte Carlo simulation; IEEE 1366 indices. TIDAK membahas blackout mitigation (di rumpun Stabilitas dan Keandalan Sistem Tenaga (Sistem Tenaga, Pembangkit, dan Distribusi))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: reliability Assessment: LOLE dan EENS untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami adequacy assessment". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perbandingan pendekatan dalam memahami adequacy assessment</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui batas keabsahan dan kegagalan model adequacy assessment; Salah tafsir yang lazim mengenai adequacy assessment; Sejarah singkat pemahaman tentang adequacy assessment; Teknik pengukuran yang terkait dengan adequacy assessment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami adequacy assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami adequacy assessment</li>
    <li>Pokok kegagalan model adequacy assessment pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adequacy assessment meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami adequacy assessment. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adequacy assessment. Pada akhir subbab, pembaca sanggup membedakan adequacy assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami adequacy assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai adequacy assessment dalam perbandingan pendekatan dalam memahami adequacy assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami adequacy assessment. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model adequacy assessment") dan subbab berikutnya ("Sejarah singkat pemahaman tentang adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adequacy assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang adequacy assessment dalam perbandingan pendekatan dalam memahami adequacy assessment</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami adequacy assessment. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai adequacy assessment") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adequacy assessment. Pada akhir subbab, pembaca sanggup membedakan adequacy assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami adequacy assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan adequacy assessment dalam perbandingan pendekatan dalam memahami adequacy assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang adequacy assessment") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada adequacy assessment rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami adequacy assessment. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam adequacy assessment dalam perbandingan pendekatan dalam memahami adequacy assessment</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami adequacy assessment. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami adequacy assessment untuk dipakai pada bab berikutnya, "Bukti dan data mengenai adequacy assessment". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami adequacy assessment dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bukti dan data mengenai adequacy assessment</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar adequacy assessment; Mekanisme adequacy assessment langkah demi langkah; Penerapan adequacy assessment pada kasus nyata; Sejarah singkat pemahaman tentang adequacy assessment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai adequacy assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian bukti dan data mengenai adequacy assessment. Pada akhir subbab, pembaca sanggup membedakan adequacy assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai adequacy assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai adequacy assessment</li>
    <li>Pokok hubungan dasar adequacy assessment pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai adequacy assessment. Ruang subbab berikutnya ("Mekanisme adequacy assessment langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adequacy assessment meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai adequacy assessment. Ke depan, hasilnya diteruskan ke "Mekanisme adequacy assessment langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adequacy assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme adequacy assessment langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian bukti dan data mengenai adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme adequacy assessment langkah demi langkah dalam bukti dan data mengenai adequacy assessment</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai adequacy assessment. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar adequacy assessment") dan subbab berikutnya ("Penerapan adequacy assessment pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan adequacy assessment pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai adequacy assessment dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada adequacy assessment, kekeliruan khas pembaca adalah tertukar antara adequacy assessment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan adequacy assessment pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian bukti dan data mengenai adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan adequacy assessment pada kasus nyata dalam bukti dan data mengenai adequacy assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai adequacy assessment. Ruang subbab sebelumnya ("Mekanisme adequacy assessment langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme adequacy assessment langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adequacy assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian bukti dan data mengenai adequacy assessment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adequacy assessment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang adequacy assessment dalam bukti dan data mengenai adequacy assessment</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai adequacy assessment. Ruang subbab sebelumnya ("Penerapan adequacy assessment pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan adequacy assessment pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian bukti dan data mengenai adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan adequacy assessment dalam bukti dan data mengenai adequacy assessment</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang adequacy assessment") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada adequacy assessment rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai adequacy assessment. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian bukti dan data mengenai adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam adequacy assessment dalam bukti dan data mengenai adequacy assessment</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai adequacy assessment. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan adequacy assessment") dan subbab berikutnya ("Sintesis sementara mengenai adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian bukti dan data mengenai adequacy assessment. Pada akhir subbab, pembaca sanggup membedakan adequacy assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai adequacy assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai adequacy assessment dalam bukti dan data mengenai adequacy assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai adequacy assessment untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan adequacy assessment". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan adequacy assessment</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar adequacy assessment; Mekanisme adequacy assessment langkah demi langkah; Bukti, data, dan contoh pendukung adequacy assessment; Salah tafsir yang lazim mengenai adequacy assessment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan adequacy assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian contoh penerapan gagasan adequacy assessment. Pada akhir subbab, pembaca sanggup membedakan adequacy assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan adequacy assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan adequacy assessment</li>
    <li>Pokok hubungan dasar adequacy assessment pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan adequacy assessment. Ruang subbab berikutnya ("Mekanisme adequacy assessment langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adequacy assessment meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan adequacy assessment. Ke depan, hasilnya diteruskan ke "Mekanisme adequacy assessment langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adequacy assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme adequacy assessment langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian contoh penerapan gagasan adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme adequacy assessment langkah demi langkah dalam contoh penerapan gagasan adequacy assessment</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan adequacy assessment. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar adequacy assessment") dan subbab berikutnya ("Bukti, data, dan contoh pendukung adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adequacy assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian contoh penerapan gagasan adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan adequacy assessment</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung adequacy assessment pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme adequacy assessment langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme adequacy assessment langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian contoh penerapan gagasan adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai adequacy assessment dalam contoh penerapan gagasan adequacy assessment</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan adequacy assessment. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung adequacy assessment") dan subbab berikutnya ("Pertanyaan terbuka terkait adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan adequacy assessment dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada adequacy assessment, kekeliruan khas pembaca adalah tertukar antara adequacy assessment dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian contoh penerapan gagasan adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait adequacy assessment dalam contoh penerapan gagasan adequacy assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai adequacy assessment") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian contoh penerapan gagasan adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan adequacy assessment dalam contoh penerapan gagasan adequacy assessment</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan adequacy assessment. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait adequacy assessment") dan subbab berikutnya ("Sintesis sementara mengenai adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada adequacy assessment rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan adequacy assessment. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian contoh penerapan gagasan adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai adequacy assessment dalam contoh penerapan gagasan adequacy assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan adequacy assessment untuk dipakai pada bab berikutnya, "Model teoretis untuk IEEE 1366 indices". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Model teoretis untuk IEEE 1366 indices</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian IEEE 1366 indices dan kedudukannya dalam bab ini; Penerapan IEEE 1366 indices pada kasus nyata; Salah tafsir yang lazim mengenai IEEE 1366 indices; Pertanyaan terbuka terkait IEEE 1366 indices. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk IEEE 1366 indices sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian model teoretis untuk IEEE 1366 indices. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 1366 indices tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IEEE 1366 indices dalam model teoretis untuk IEEE 1366 indices</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — IEEE 1366 indices — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk IEEE 1366 indices. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk IEEE 1366 indices. Ruang subbab berikutnya ("Penerapan IEEE 1366 indices pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IEEE 1366 indices meletakkan bekal bagi seluruh rangkaian model teoretis untuk IEEE 1366 indices. Ke depan, hasilnya diteruskan ke "Penerapan IEEE 1366 indices pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan IEEE 1366 indices pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian model teoretis untuk IEEE 1366 indices. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IEEE 1366 indices dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IEEE 1366 indices pada kasus nyata dalam model teoretis untuk IEEE 1366 indices</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (IEEE 1366 indices) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk IEEE 1366 indices umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk IEEE 1366 indices. Ruang subbab sebelumnya ("Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IEEE 1366 indices ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian model teoretis untuk IEEE 1366 indices. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 1366 indices — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai IEEE 1366 indices dalam model teoretis untuk IEEE 1366 indices</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan IEEE 1366 indices pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan IEEE 1366 indices pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IEEE 1366 indices ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian model teoretis untuk IEEE 1366 indices. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 1366 indices — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IEEE 1366 indices dalam model teoretis untuk IEEE 1366 indices</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 1366 indices dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 1366 indices bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 1366 indices dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk IEEE 1366 indices diambil kasus yang memuat IEEE 1366 indices, lalu IEEE 1366 indices dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 1366 indices dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 1366 indices harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk IEEE 1366 indices. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai IEEE 1366 indices") dan subbab berikutnya ("Sintesis sementara mengenai IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk IEEE 1366 indices dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian model teoretis untuk IEEE 1366 indices. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 1366 indices tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai IEEE 1366 indices dalam model teoretis untuk IEEE 1366 indices</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — IEEE 1366 indices — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk IEEE 1366 indices. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk IEEE 1366 indices untuk dipakai pada bab berikutnya, "Loss of Load Expectation (LOLE)". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Loss of Load Expectation (LOLE)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar loss of Load Expectation (LOLE); Penerapan loss of Load Expectation (LOLE) pada kasus nyata; Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE); Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan loss of Load Expectation (LOLE) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian loss of Load Expectation (LOLE). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loss of Load Expectation (LOLE) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam loss of Load Expectation (LOLE)</li>
    <li>Pokok hubungan dasar loss of Load Expectation (LOLE) pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loss of Load Expectation (LOLE) dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — loss of Load Expectation (LOLE) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam loss of Load Expectation (LOLE). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loss of Load Expectation (LOLE) bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loss of Load Expectation (LOLE) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi loss of Load Expectation (LOLE) diambil kasus yang memuat loss of Load Expectation (LOLE), lalu loss of Load Expectation (LOLE) dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loss of Load Expectation (LOLE) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loss of Load Expectation (LOLE) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam loss of Load Expectation (LOLE). Ruang subbab berikutnya ("Penerapan loss of Load Expectation (LOLE) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loss of Load Expectation (LOLE) meletakkan bekal bagi seluruh rangkaian loss of Load Expectation (LOLE). Ke depan, hasilnya diteruskan ke "Penerapan loss of Load Expectation (LOLE) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan loss of Load Expectation (LOLE) dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loss of Load Expectation (LOLE), kekeliruan khas pembaca adalah tertukar antara loss of Load Expectation (LOLE) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan loss of Load Expectation (LOLE) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian loss of Load Expectation (LOLE). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loss of Load Expectation (LOLE) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan loss of Load Expectation (LOLE) pada kasus nyata dalam loss of Load Expectation (LOLE)</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loss of Load Expectation (LOLE), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — loss of Load Expectation (LOLE) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam loss of Load Expectation (LOLE). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loss of Load Expectation (LOLE).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loss of Load Expectation (LOLE), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang loss of Load Expectation (LOLE) yang memuat loss of Load Expectation (LOLE): diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada loss of Load Expectation (LOLE) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loss of Load Expectation (LOLE) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loss of Load Expectation (LOLE), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loss of Load Expectation (LOLE)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada loss of Load Expectation (LOLE) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian loss of Load Expectation (LOLE). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loss of Load Expectation (LOLE) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam loss of Load Expectation (LOLE)</li>
    <li>Pokok kegagalan model loss of Load Expectation (LOLE) pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loss of Load Expectation (LOLE), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — loss of Load Expectation (LOLE) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam loss of Load Expectation (LOLE). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loss of Load Expectation (LOLE).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loss of Load Expectation (LOLE), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang loss of Load Expectation (LOLE) yang memuat loss of Load Expectation (LOLE): diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada loss of Load Expectation (LOLE) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loss of Load Expectation (LOLE) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loss of Load Expectation (LOLE), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Penerapan loss of Load Expectation (LOLE) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan loss of Load Expectation (LOLE) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian loss of Load Expectation (LOLE). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loss of Load Expectation (LOLE) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai loss of Load Expectation (LOLE) dalam loss of Load Expectation (LOLE)</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loss of Load Expectation (LOLE) dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (loss of Load Expectation (LOLE)) diurai lebih dulu, sebab kekeliruan pada loss of Load Expectation (LOLE) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loss of Load Expectation (LOLE) bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loss of Load Expectation (LOLE) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi loss of Load Expectation (LOLE) diambil kasus yang memuat loss of Load Expectation (LOLE), lalu loss of Load Expectation (LOLE) dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loss of Load Expectation (LOLE) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loss of Load Expectation (LOLE) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini loss of Load Expectation (LOLE) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan loss of Load Expectation (LOLE) dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loss of Load Expectation (LOLE), kekeliruan khas pembaca adalah tertukar antara loss of Load Expectation (LOLE) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian loss of Load Expectation (LOLE). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loss of Load Expectation (LOLE) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE) dalam loss of Load Expectation (LOLE)</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loss of Load Expectation (LOLE), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (loss of Load Expectation (LOLE)) diurai lebih dulu, sebab kekeliruan pada loss of Load Expectation (LOLE) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loss of Load Expectation (LOLE).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loss of Load Expectation (LOLE), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang loss of Load Expectation (LOLE) yang memuat loss of Load Expectation (LOLE): diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada loss of Load Expectation (LOLE) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loss of Load Expectation (LOLE) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loss of Load Expectation (LOLE), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal loss of Load Expectation (LOLE) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan monte Carlo simulation". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada loss of Load Expectation (LOLE) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Contoh penerapan gagasan monte Carlo simulation</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian monte Carlo simulation dan kedudukannya dalam bab ini; Mekanisme monte Carlo simulation langkah demi langkah; Bukti, data, dan contoh pendukung monte Carlo simulation; Batas keabsahan dan kegagalan model monte Carlo simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan monte Carlo simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian monte Carlo simulation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian contoh penerapan gagasan monte Carlo simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai monte Carlo simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian monte Carlo simulation dalam contoh penerapan gagasan monte Carlo simulation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — monte Carlo simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan monte Carlo simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan monte Carlo simulation. Ruang subbab berikutnya ("Mekanisme monte Carlo simulation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, monte Carlo simulation meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan monte Carlo simulation. Ke depan, hasilnya diteruskan ke "Mekanisme monte Carlo simulation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme monte Carlo simulation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian contoh penerapan gagasan monte Carlo simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme monte Carlo simulation langkah demi langkah dalam contoh penerapan gagasan monte Carlo simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah monte Carlo simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — monte Carlo simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan monte Carlo simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks monte Carlo simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada monte Carlo simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan monte Carlo simulation yang memuat monte Carlo simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada monte Carlo simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada monte Carlo simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada monte Carlo simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan monte Carlo simulation. Ruang subbab sebelumnya ("Pengertian monte Carlo simulation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian monte Carlo simulation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada monte Carlo simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian contoh penerapan gagasan monte Carlo simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan monte Carlo simulation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung monte Carlo simulation pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: monte Carlo simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — monte Carlo simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan monte Carlo simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada monte Carlo simulation bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal monte Carlo simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan monte Carlo simulation diambil kasus yang memuat monte Carlo simulation, lalu monte Carlo simulation dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data monte Carlo simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga monte Carlo simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan monte Carlo simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme monte Carlo simulation langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme monte Carlo simulation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan monte Carlo simulation dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian contoh penerapan gagasan monte Carlo simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil monte Carlo simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan monte Carlo simulation</li>
    <li>Pokok kegagalan model monte Carlo simulation pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah monte Carlo simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks monte Carlo simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada monte Carlo simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan monte Carlo simulation yang memuat monte Carlo simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada monte Carlo simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada monte Carlo simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada monte Carlo simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan monte Carlo simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung monte Carlo simulation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian contoh penerapan gagasan monte Carlo simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan monte Carlo simulation dalam contoh penerapan gagasan monte Carlo simulation</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: monte Carlo simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada monte Carlo simulation bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal monte Carlo simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan monte Carlo simulation diambil kasus yang memuat monte Carlo simulation, lalu monte Carlo simulation dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data monte Carlo simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga monte Carlo simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan monte Carlo simulation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model monte Carlo simulation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan monte Carlo simulation dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada monte Carlo simulation, kekeliruan khas pembaca adalah tertukar antara monte Carlo simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian contoh penerapan gagasan monte Carlo simulation. Pada akhir subbab, pembaca sanggup membedakan monte Carlo simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan monte Carlo simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam monte Carlo simulation dalam contoh penerapan gagasan monte Carlo simulation</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah monte Carlo simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — monte Carlo simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan monte Carlo simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks monte Carlo simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada monte Carlo simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan monte Carlo simulation yang memuat monte Carlo simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada monte Carlo simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada monte Carlo simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada monte Carlo simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan monte Carlo simulation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan monte Carlo simulation") dan subbab berikutnya ("Sintesis sementara mengenai monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian contoh penerapan gagasan monte Carlo simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil monte Carlo simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai monte Carlo simulation dalam contoh penerapan gagasan monte Carlo simulation</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah monte Carlo simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — monte Carlo simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan monte Carlo simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks monte Carlo simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada monte Carlo simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan monte Carlo simulation yang memuat monte Carlo simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada monte Carlo simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada monte Carlo simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada monte Carlo simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan monte Carlo simulation. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan monte Carlo simulation untuk dipakai pada bab berikutnya, "Mekanisme di balik adequacy assessment". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Mekanisme di balik adequacy assessment</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian adequacy assessment dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar adequacy assessment; Bukti, data, dan contoh pendukung adequacy assessment; Batas keabsahan dan kegagalan model adequacy assessment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik adequacy assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian adequacy assessment dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian mekanisme di balik adequacy assessment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adequacy assessment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian adequacy assessment dalam mekanisme di balik adequacy assessment</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik adequacy assessment. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adequacy assessment meletakkan bekal bagi seluruh rangkaian mekanisme di balik adequacy assessment. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik adequacy assessment dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian mekanisme di balik adequacy assessment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adequacy assessment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik adequacy assessment</li>
    <li>Pokok hubungan dasar adequacy assessment pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian adequacy assessment dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian adequacy assessment dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adequacy assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian mekanisme di balik adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik adequacy assessment</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung adequacy assessment pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar adequacy assessment") dan subbab berikutnya ("Batas keabsahan dan kegagalan model adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik adequacy assessment dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian mekanisme di balik adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik adequacy assessment</li>
    <li>Pokok kegagalan model adequacy assessment pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik adequacy assessment. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung adequacy assessment") dan subbab berikutnya ("Sejarah singkat pemahaman tentang adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik adequacy assessment dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian mekanisme di balik adequacy assessment. Pada akhir subbab, pembaca sanggup membedakan adequacy assessment dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik adequacy assessment.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang adequacy assessment dalam mekanisme di balik adequacy assessment</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik adequacy assessment. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model adequacy assessment") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian mekanisme di balik adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan adequacy assessment dalam mekanisme di balik adequacy assessment</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik adequacy assessment. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang adequacy assessment") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada adequacy assessment rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik adequacy assessment. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian mekanisme di balik adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam adequacy assessment dalam mekanisme di balik adequacy assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik adequacy assessment untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS)". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian expected Energy Not Served (EENS) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar expected Energy Not Served (EENS); Mekanisme expected Energy Not Served (EENS) langkah demi langkah; Bukti, data, dan contoh pendukung expected Energy Not Served (EENS). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian expected Energy Not Served (EENS) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan expected Energy Not Served (EENS) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok expected Energy Not Served (EENS) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian expected Energy Not Served (EENS) dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah expected Energy Not Served (EENS), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — expected Energy Not Served (EENS) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks expected Energy Not Served (EENS).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada expected Energy Not Served (EENS), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) yang memuat expected Energy Not Served (EENS): diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada expected Energy Not Served (EENS) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada expected Energy Not Served (EENS) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada expected Energy Not Served (EENS), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar expected Energy Not Served (EENS)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, expected Energy Not Served (EENS) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar expected Energy Not Served (EENS)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar expected Energy Not Served (EENS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan expected Energy Not Served (EENS) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok expected Energy Not Served (EENS) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS)</li>
    <li>Pokok hubungan dasar expected Energy Not Served (EENS) pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti expected Energy Not Served (EENS) sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — expected Energy Not Served (EENS) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur expected Energy Not Served (EENS) diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi expected Energy Not Served (EENS) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus expected Energy Not Served (EENS) dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada expected Energy Not Served (EENS), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data expected Energy Not Served (EENS) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang expected Energy Not Served (EENS) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Ruang subbab sebelumnya ("Pengertian expected Energy Not Served (EENS) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme expected Energy Not Served (EENS) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian expected Energy Not Served (EENS) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, expected Energy Not Served (EENS) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme expected Energy Not Served (EENS) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil expected Energy Not Served (EENS) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada expected Energy Not Served (EENS) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ETAP mensimulasikan aliran beban dan hubung singkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme expected Energy Not Served (EENS) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan expected Energy Not Served (EENS) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai expected Energy Not Served (EENS) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme expected Energy Not Served (EENS) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS)</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti expected Energy Not Served (EENS) sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — expected Energy Not Served (EENS) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur expected Energy Not Served (EENS) diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi expected Energy Not Served (EENS) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus expected Energy Not Served (EENS) dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada expected Energy Not Served (EENS), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data expected Energy Not Served (EENS) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang expected Energy Not Served (EENS) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar expected Energy Not Served (EENS)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung expected Energy Not Served (EENS)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar expected Energy Not Served (EENS)" sebagai bekal masuk; tanpa bekal itu, expected Energy Not Served (EENS) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung expected Energy Not Served (EENS)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil expected Energy Not Served (EENS) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada expected Energy Not Served (EENS) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung expected Energy Not Served (EENS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan expected Energy Not Served (EENS) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok expected Energy Not Served (EENS) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung expected Energy Not Served (EENS) pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah expected Energy Not Served (EENS), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (expected Energy Not Served (EENS)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks expected Energy Not Served (EENS).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada expected Energy Not Served (EENS), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) yang memuat expected Energy Not Served (EENS): diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada expected Energy Not Served (EENS) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada expected Energy Not Served (EENS) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada expected Energy Not Served (EENS), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme expected Energy Not Served (EENS) langkah demi langkah") dan subbab berikutnya ("Penerapan expected Energy Not Served (EENS) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme expected Energy Not Served (EENS) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, expected Energy Not Served (EENS) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan expected Energy Not Served (EENS) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan expected Energy Not Served (EENS) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan expected Energy Not Served (EENS) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Pada akhir subbab, pembaca sanggup membedakan expected Energy Not Served (EENS) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan expected Energy Not Served (EENS) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS)</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti expected Energy Not Served (EENS) sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — expected Energy Not Served (EENS) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur expected Energy Not Served (EENS) diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi expected Energy Not Served (EENS) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus expected Energy Not Served (EENS) dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada expected Energy Not Served (EENS), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data expected Energy Not Served (EENS) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang expected Energy Not Served (EENS) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung expected Energy Not Served (EENS)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai expected Energy Not Served (EENS)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung expected Energy Not Served (EENS)" sebagai bekal masuk; tanpa bekal itu, expected Energy Not Served (EENS) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai expected Energy Not Served (EENS)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil expected Energy Not Served (EENS) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada expected Energy Not Served (EENS) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai expected Energy Not Served (EENS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan expected Energy Not Served (EENS) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil expected Energy Not Served (EENS) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai expected Energy Not Served (EENS) dalam parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS)</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah expected Energy Not Served (EENS), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (expected Energy Not Served (EENS)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks expected Energy Not Served (EENS).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada expected Energy Not Served (EENS), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) yang memuat expected Energy Not Served (EENS): diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada expected Energy Not Served (EENS) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada expected Energy Not Served (EENS) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada expected Energy Not Served (EENS), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan expected Energy Not Served (EENS) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan expected Energy Not Served (EENS) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, expected Energy Not Served (EENS) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada expected Energy Not Served (EENS) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar loss of Load Expectation (LOLE)". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada expected Energy Not Served (EENS) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar loss of Load Expectation (LOLE)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian loss of Load Expectation (LOLE) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE); Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE); Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar loss of Load Expectation (LOLE) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian loss of Load Expectation (LOLE) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian pertanyaan terbuka seputar loss of Load Expectation (LOLE). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loss of Load Expectation (LOLE) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian loss of Load Expectation (LOLE) dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loss of Load Expectation (LOLE) sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (loss of Load Expectation (LOLE)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar loss of Load Expectation (LOLE) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loss of Load Expectation (LOLE) diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loss of Load Expectation (LOLE) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loss of Load Expectation (LOLE) dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada loss of Load Expectation (LOLE), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loss of Load Expectation (LOLE) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loss of Load Expectation (LOLE) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loss of Load Expectation (LOLE) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar loss of Load Expectation (LOLE). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loss of Load Expectation (LOLE) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian pertanyaan terbuka seputar loss of Load Expectation (LOLE). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loss of Load Expectation (LOLE) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE)</li>
    <li>Pokok kegagalan model loss of Load Expectation (LOLE) pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loss of Load Expectation (LOLE) sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — loss of Load Expectation (LOLE) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar loss of Load Expectation (LOLE), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loss of Load Expectation (LOLE) diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loss of Load Expectation (LOLE) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loss of Load Expectation (LOLE) dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada loss of Load Expectation (LOLE), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loss of Load Expectation (LOLE) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loss of Load Expectation (LOLE) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Pengertian loss of Load Expectation (LOLE) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian loss of Load Expectation (LOLE) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loss of Load Expectation (LOLE) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian pertanyaan terbuka seputar loss of Load Expectation (LOLE). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loss of Load Expectation (LOLE) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai loss of Load Expectation (LOLE) dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE)</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loss of Load Expectation (LOLE) dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (loss of Load Expectation (LOLE)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar loss of Load Expectation (LOLE) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loss of Load Expectation (LOLE) bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loss of Load Expectation (LOLE) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar loss of Load Expectation (LOLE) diambil kasus yang memuat loss of Load Expectation (LOLE), lalu loss of Load Expectation (LOLE) dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loss of Load Expectation (LOLE) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loss of Load Expectation (LOLE) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar loss of Load Expectation (LOLE) dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loss of Load Expectation (LOLE), kekeliruan khas pembaca adalah tertukar antara loss of Load Expectation (LOLE) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian pertanyaan terbuka seputar loss of Load Expectation (LOLE). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loss of Load Expectation (LOLE) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE) dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE)</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loss of Load Expectation (LOLE), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — loss of Load Expectation (LOLE) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loss of Load Expectation (LOLE).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loss of Load Expectation (LOLE), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar loss of Load Expectation (LOLE) yang memuat loss of Load Expectation (LOLE): diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada loss of Load Expectation (LOLE) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loss of Load Expectation (LOLE) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loss of Load Expectation (LOLE), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar loss of Load Expectation (LOLE) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)") dan subbab berikutnya ("Sintesis sementara mengenai loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada loss of Load Expectation (LOLE) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian pertanyaan terbuka seputar loss of Load Expectation (LOLE). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loss of Load Expectation (LOLE) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai loss of Load Expectation (LOLE) dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE)</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loss of Load Expectation (LOLE), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — loss of Load Expectation (LOLE) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar loss of Load Expectation (LOLE), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loss of Load Expectation (LOLE).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loss of Load Expectation (LOLE), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar loss of Load Expectation (LOLE) yang memuat loss of Load Expectation (LOLE): diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada loss of Load Expectation (LOLE) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loss of Load Expectation (LOLE) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loss of Load Expectation (LOLE), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar loss of Load Expectation (LOLE) untuk dipakai pada bab berikutnya, "Teknik analisis terkait IEEE 1366 indices". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Teknik analisis terkait IEEE 1366 indices</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian IEEE 1366 indices dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar IEEE 1366 indices; Bukti, data, dan contoh pendukung IEEE 1366 indices; Batas keabsahan dan kegagalan model IEEE 1366 indices. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait IEEE 1366 indices sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian teknik analisis terkait IEEE 1366 indices. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 1366 indices — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IEEE 1366 indices dalam teknik analisis terkait IEEE 1366 indices</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IEEE 1366 indices sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IEEE 1366 indices diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IEEE 1366 indices pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IEEE 1366 indices dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada IEEE 1366 indices, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IEEE 1366 indices yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IEEE 1366 indices dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait IEEE 1366 indices. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IEEE 1366 indices meletakkan bekal bagi seluruh rangkaian teknik analisis terkait IEEE 1366 indices. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IEEE 1366 indices sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian teknik analisis terkait IEEE 1366 indices. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 1366 indices tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait IEEE 1366 indices</li>
    <li>Pokok hubungan dasar IEEE 1366 indices pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IEEE 1366 indices sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IEEE 1366 indices diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IEEE 1366 indices pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IEEE 1366 indices dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada IEEE 1366 indices, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IEEE 1366 indices yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IEEE 1366 indices dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait IEEE 1366 indices. Ruang subbab sebelumnya ("Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IEEE 1366 indices sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada IEEE 1366 indices rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait IEEE 1366 indices. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian teknik analisis terkait IEEE 1366 indices. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 1366 indices tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait IEEE 1366 indices</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung IEEE 1366 indices pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IEEE 1366 indices sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IEEE 1366 indices diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IEEE 1366 indices pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IEEE 1366 indices dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada IEEE 1366 indices, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IEEE 1366 indices yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IEEE 1366 indices dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IEEE 1366 indices") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IEEE 1366 indices sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian teknik analisis terkait IEEE 1366 indices. Pada akhir subbab, pembaca sanggup membedakan IEEE 1366 indices dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait IEEE 1366 indices.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait IEEE 1366 indices</li>
    <li>Pokok kegagalan model IEEE 1366 indices pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 1366 indices dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 1366 indices bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 1366 indices dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait IEEE 1366 indices diambil kasus yang memuat IEEE 1366 indices, lalu IEEE 1366 indices dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 1366 indices dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 1366 indices harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung IEEE 1366 indices") dan subbab berikutnya ("Salah tafsir yang lazim mengenai IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait IEEE 1366 indices dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian teknik analisis terkait IEEE 1366 indices. Pada akhir subbab, pembaca sanggup membedakan IEEE 1366 indices dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait IEEE 1366 indices.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai IEEE 1366 indices dalam teknik analisis terkait IEEE 1366 indices</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 1366 indices dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (IEEE 1366 indices) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait IEEE 1366 indices umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 1366 indices bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 1366 indices dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait IEEE 1366 indices diambil kasus yang memuat IEEE 1366 indices, lalu IEEE 1366 indices dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 1366 indices dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 1366 indices harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IEEE 1366 indices") dan subbab berikutnya ("Sejarah singkat pemahaman tentang IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait IEEE 1366 indices dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IEEE 1366 indices, kekeliruan khas pembaca adalah tertukar antara IEEE 1366 indices dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian teknik analisis terkait IEEE 1366 indices. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 1366 indices tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang IEEE 1366 indices dalam teknik analisis terkait IEEE 1366 indices</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 1366 indices dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 1366 indices bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 1366 indices dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait IEEE 1366 indices diambil kasus yang memuat IEEE 1366 indices, lalu IEEE 1366 indices dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 1366 indices dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 1366 indices harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait IEEE 1366 indices untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan IEEE 1366 indices". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait IEEE 1366 indices dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Contoh penerapan gagasan IEEE 1366 indices</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar IEEE 1366 indices; Mekanisme IEEE 1366 indices langkah demi langkah; Penerapan IEEE 1366 indices pada kasus nyata; Batas keabsahan dan kegagalan model IEEE 1366 indices. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan IEEE 1366 indices sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian contoh penerapan gagasan IEEE 1366 indices. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 1366 indices — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan IEEE 1366 indices</li>
    <li>Pokok hubungan dasar IEEE 1366 indices pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (IEEE 1366 indices) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan IEEE 1366 indices umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme IEEE 1366 indices langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IEEE 1366 indices meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan IEEE 1366 indices. Ke depan, hasilnya diteruskan ke "Mekanisme IEEE 1366 indices langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IEEE 1366 indices ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme IEEE 1366 indices langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian contoh penerapan gagasan IEEE 1366 indices. Pada akhir subbab, pembaca sanggup membedakan IEEE 1366 indices dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan IEEE 1366 indices.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme IEEE 1366 indices langkah demi langkah dalam contoh penerapan gagasan IEEE 1366 indices</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 1366 indices dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (IEEE 1366 indices) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan IEEE 1366 indices umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 1366 indices bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 1366 indices dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan IEEE 1366 indices diambil kasus yang memuat IEEE 1366 indices, lalu IEEE 1366 indices dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 1366 indices dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 1366 indices harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan IEEE 1366 indices. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IEEE 1366 indices") dan subbab berikutnya ("Penerapan IEEE 1366 indices pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan IEEE 1366 indices pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan IEEE 1366 indices dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IEEE 1366 indices, kekeliruan khas pembaca adalah tertukar antara IEEE 1366 indices dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan IEEE 1366 indices pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian contoh penerapan gagasan IEEE 1366 indices. Pada akhir subbab, pembaca sanggup membedakan IEEE 1366 indices dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan IEEE 1366 indices.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IEEE 1366 indices pada kasus nyata dalam contoh penerapan gagasan IEEE 1366 indices</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan IEEE 1366 indices. Ruang subbab sebelumnya ("Mekanisme IEEE 1366 indices langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme IEEE 1366 indices langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IEEE 1366 indices ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian contoh penerapan gagasan IEEE 1366 indices. Pada akhir subbab, pembaca sanggup membedakan IEEE 1366 indices dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan IEEE 1366 indices.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan IEEE 1366 indices</li>
    <li>Pokok kegagalan model IEEE 1366 indices pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IEEE 1366 indices sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (IEEE 1366 indices) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan IEEE 1366 indices umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IEEE 1366 indices diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IEEE 1366 indices pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IEEE 1366 indices dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada IEEE 1366 indices, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IEEE 1366 indices yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IEEE 1366 indices dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan IEEE 1366 indices. Ruang subbab sebelumnya ("Penerapan IEEE 1366 indices pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan IEEE 1366 indices pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IEEE 1366 indices sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian contoh penerapan gagasan IEEE 1366 indices. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 1366 indices — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IEEE 1366 indices dalam contoh penerapan gagasan IEEE 1366 indices</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — IEEE 1366 indices — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan IEEE 1366 indices. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan IEEE 1366 indices. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IEEE 1366 indices") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IEEE 1366 indices ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian contoh penerapan gagasan IEEE 1366 indices. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 1366 indices tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam IEEE 1366 indices dalam contoh penerapan gagasan IEEE 1366 indices</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan IEEE 1366 indices untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang adequacy assessment". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sejarah perkembangan pemahaman tentang adequacy assessment</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian adequacy assessment dan kedudukannya dalam bab ini; Mekanisme adequacy assessment langkah demi langkah; Batas keabsahan dan kegagalan model adequacy assessment; Sejarah singkat pemahaman tentang adequacy assessment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang adequacy assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian adequacy assessment dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang adequacy assessment. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adequacy assessment dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian adequacy assessment dalam sejarah perkembangan pemahaman tentang adequacy assessment</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang adequacy assessment. Ruang subbab berikutnya ("Mekanisme adequacy assessment langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adequacy assessment meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang adequacy assessment. Ke depan, hasilnya diteruskan ke "Mekanisme adequacy assessment langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme adequacy assessment langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme adequacy assessment langkah demi langkah dalam sejarah perkembangan pemahaman tentang adequacy assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang adequacy assessment. Ruang subbab sebelumnya ("Pengertian adequacy assessment dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian adequacy assessment dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adequacy assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang adequacy assessment</li>
    <li>Pokok kegagalan model adequacy assessment pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang adequacy assessment. Ruang subbab sebelumnya ("Mekanisme adequacy assessment langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme adequacy assessment langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang adequacy assessment dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang adequacy assessment dalam sejarah perkembangan pemahaman tentang adequacy assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — adequacy assessment — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang adequacy assessment. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang adequacy assessment. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model adequacy assessment") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang adequacy assessment dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang adequacy assessment. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adequacy assessment — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam adequacy assessment dalam sejarah perkembangan pemahaman tentang adequacy assessment</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang adequacy assessment. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang adequacy assessment untuk dipakai pada bab berikutnya, "Studi kasus: monte Carlo simulation pada sistem nyata". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi kasus: monte Carlo simulation pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui bukti, data, dan contoh pendukung monte Carlo simulation; Penerapan monte Carlo simulation pada kasus nyata; Pertanyaan terbuka terkait monte Carlo simulation; Teknik pengukuran yang terkait dengan monte Carlo simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: monte Carlo simulation pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian studi kasus: monte Carlo simulation pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: monte Carlo simulation pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung monte Carlo simulation pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah monte Carlo simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada studi kasus: monte Carlo simulation pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks monte Carlo simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada monte Carlo simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: monte Carlo simulation pada sistem nyata yang memuat monte Carlo simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada monte Carlo simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada monte Carlo simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada monte Carlo simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: monte Carlo simulation pada sistem nyata. Ruang subbab berikutnya ("Penerapan monte Carlo simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, monte Carlo simulation meletakkan bekal bagi seluruh rangkaian studi kasus: monte Carlo simulation pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan monte Carlo simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan monte Carlo simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian studi kasus: monte Carlo simulation pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan monte Carlo simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: monte Carlo simulation pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan monte Carlo simulation pada kasus nyata dalam studi kasus: monte Carlo simulation pada sistem nyata</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada studi kasus: monte Carlo simulation pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: monte Carlo simulation pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung monte Carlo simulation") dan subbab berikutnya ("Pertanyaan terbuka terkait monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada monte Carlo simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: monte Carlo simulation pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian studi kasus: monte Carlo simulation pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait monte Carlo simulation dalam studi kasus: monte Carlo simulation pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — monte Carlo simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: monte Carlo simulation pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: monte Carlo simulation pada sistem nyata. Ruang subbab sebelumnya ("Penerapan monte Carlo simulation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan monte Carlo simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian studi kasus: monte Carlo simulation pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil monte Carlo simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan monte Carlo simulation dalam studi kasus: monte Carlo simulation pada sistem nyata</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — monte Carlo simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: monte Carlo simulation pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: monte Carlo simulation pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait monte Carlo simulation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada monte Carlo simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: monte Carlo simulation pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian studi kasus: monte Carlo simulation pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam monte Carlo simulation dalam studi kasus: monte Carlo simulation pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah monte Carlo simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — monte Carlo simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: monte Carlo simulation pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks monte Carlo simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada monte Carlo simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: monte Carlo simulation pada sistem nyata yang memuat monte Carlo simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada monte Carlo simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada monte Carlo simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada monte Carlo simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: monte Carlo simulation pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan monte Carlo simulation") dan subbab berikutnya ("Sintesis sementara mengenai monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian studi kasus: monte Carlo simulation pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil monte Carlo simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai monte Carlo simulation dalam studi kasus: monte Carlo simulation pada sistem nyata</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah monte Carlo simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — monte Carlo simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: monte Carlo simulation pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks monte Carlo simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada monte Carlo simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: monte Carlo simulation pada sistem nyata yang memuat monte Carlo simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada monte Carlo simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada monte Carlo simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada monte Carlo simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: monte Carlo simulation pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: monte Carlo simulation pada sistem nyata untuk dipakai pada bab berikutnya, "Teknik analisis terkait monte Carlo simulation". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Teknik analisis terkait monte Carlo simulation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar monte Carlo simulation; Mekanisme monte Carlo simulation langkah demi langkah; Salah tafsir yang lazim mengenai monte Carlo simulation; Pertanyaan terbuka terkait monte Carlo simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait monte Carlo simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian teknik analisis terkait monte Carlo simulation. Pada akhir subbab, pembaca sanggup membedakan monte Carlo simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait monte Carlo simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait monte Carlo simulation</li>
    <li>Pokok hubungan dasar monte Carlo simulation pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: monte Carlo simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada monte Carlo simulation bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal monte Carlo simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait monte Carlo simulation diambil kasus yang memuat monte Carlo simulation, lalu monte Carlo simulation dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data monte Carlo simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga monte Carlo simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait monte Carlo simulation. Ruang subbab berikutnya ("Mekanisme monte Carlo simulation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, monte Carlo simulation meletakkan bekal bagi seluruh rangkaian teknik analisis terkait monte Carlo simulation. Ke depan, hasilnya diteruskan ke "Mekanisme monte Carlo simulation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait monte Carlo simulation dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada monte Carlo simulation, kekeliruan khas pembaca adalah tertukar antara monte Carlo simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme monte Carlo simulation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian teknik analisis terkait monte Carlo simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai monte Carlo simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme monte Carlo simulation langkah demi langkah dalam teknik analisis terkait monte Carlo simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait monte Carlo simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar monte Carlo simulation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada monte Carlo simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait monte Carlo simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian teknik analisis terkait monte Carlo simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai monte Carlo simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai monte Carlo simulation dalam teknik analisis terkait monte Carlo simulation</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah monte Carlo simulation, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — monte Carlo simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait monte Carlo simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks monte Carlo simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada monte Carlo simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait monte Carlo simulation yang memuat monte Carlo simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada monte Carlo simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada monte Carlo simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada monte Carlo simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait monte Carlo simulation. Ruang subbab sebelumnya ("Mekanisme monte Carlo simulation langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme monte Carlo simulation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada monte Carlo simulation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian teknik analisis terkait monte Carlo simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil monte Carlo simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait monte Carlo simulation dalam teknik analisis terkait monte Carlo simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: monte Carlo simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada monte Carlo simulation bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal monte Carlo simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait monte Carlo simulation diambil kasus yang memuat monte Carlo simulation, lalu monte Carlo simulation dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data monte Carlo simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga monte Carlo simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait monte Carlo simulation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai monte Carlo simulation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait monte Carlo simulation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian teknik analisis terkait monte Carlo simulation. Pada akhir subbab, pembaca sanggup membedakan monte Carlo simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait monte Carlo simulation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang monte Carlo simulation dalam teknik analisis terkait monte Carlo simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — monte Carlo simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait monte Carlo simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait monte Carlo simulation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait monte Carlo simulation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian teknik analisis terkait monte Carlo simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam monte Carlo simulation dalam teknik analisis terkait monte Carlo simulation</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait monte Carlo simulation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait monte Carlo simulation untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami monte Carlo simulation". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan pendekatan dalam memahami monte Carlo simulation</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian monte Carlo simulation dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung monte Carlo simulation; Penerapan monte Carlo simulation pada kasus nyata; Salah tafsir yang lazim mengenai monte Carlo simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami monte Carlo simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian monte Carlo simulation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami monte Carlo simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian monte Carlo simulation dalam perbandingan pendekatan dalam memahami monte Carlo simulation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — monte Carlo simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami monte Carlo simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, monte Carlo simulation meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami monte Carlo simulation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami monte Carlo simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami monte Carlo simulation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung monte Carlo simulation pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Ruang subbab sebelumnya ("Pengertian monte Carlo simulation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan monte Carlo simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian monte Carlo simulation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan monte Carlo simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan monte Carlo simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami monte Carlo simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil monte Carlo simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan monte Carlo simulation pada kasus nyata dalam perbandingan pendekatan dalam memahami monte Carlo simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — monte Carlo simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami monte Carlo simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung monte Carlo simulation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada monte Carlo simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami monte Carlo simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil monte Carlo simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai monte Carlo simulation dalam perbandingan pendekatan dalam memahami monte Carlo simulation</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — monte Carlo simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami monte Carlo simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Ruang subbab sebelumnya ("Penerapan monte Carlo simulation pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan monte Carlo simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada monte Carlo simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami monte Carlo simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai monte Carlo simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait monte Carlo simulation dalam perbandingan pendekatan dalam memahami monte Carlo simulation</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami monte Carlo simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai monte Carlo simulation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami monte Carlo simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil monte Carlo simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan monte Carlo simulation dalam perbandingan pendekatan dalam memahami monte Carlo simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti monte Carlo simulation sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (monte Carlo simulation) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami monte Carlo simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur monte Carlo simulation diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi monte Carlo simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus monte Carlo simulation dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada monte Carlo simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data monte Carlo simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang monte Carlo simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait monte Carlo simulation") dan subbab berikutnya ("Sintesis sementara mengenai monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai monte Carlo simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil monte Carlo simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada monte Carlo simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai monte Carlo simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan monte Carlo simulation secara tepat dalam rangkaian perbandingan pendekatan dalam memahami monte Carlo simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok monte Carlo simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai monte Carlo simulation dalam perbandingan pendekatan dalam memahami monte Carlo simulation</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: monte Carlo simulation dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — monte Carlo simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami monte Carlo simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada monte Carlo simulation bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal monte Carlo simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami monte Carlo simulation diambil kasus yang memuat monte Carlo simulation, lalu monte Carlo simulation dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data monte Carlo simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga monte Carlo simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami monte Carlo simulation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan monte Carlo simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan monte Carlo simulation" sebagai bekal masuk; tanpa bekal itu, monte Carlo simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami monte Carlo simulation untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar adequacy assessment". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami monte Carlo simulation dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pertanyaan terbuka seputar adequacy assessment</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar adequacy assessment; Bukti, data, dan contoh pendukung adequacy assessment; Pertanyaan terbuka terkait adequacy assessment; Sejarah singkat pemahaman tentang adequacy assessment. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar adequacy assessment sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian pertanyaan terbuka seputar adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar adequacy assessment</li>
    <li>Pokok hubungan dasar adequacy assessment pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adequacy assessment, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adequacy assessment.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adequacy assessment, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar adequacy assessment yang memuat adequacy assessment: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada adequacy assessment baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adequacy assessment diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adequacy assessment, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar adequacy assessment. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adequacy assessment meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar adequacy assessment. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adequacy assessment ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian pertanyaan terbuka seputar adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar adequacy assessment</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung adequacy assessment pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adequacy assessment sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adequacy assessment diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adequacy assessment pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adequacy assessment dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada adequacy assessment, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adequacy assessment yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adequacy assessment dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar adequacy assessment. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar adequacy assessment") dan subbab berikutnya ("Pertanyaan terbuka terkait adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adequacy assessment sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian pertanyaan terbuka seputar adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait adequacy assessment dalam pertanyaan terbuka seputar adequacy assessment</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (adequacy assessment) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar adequacy assessment umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar adequacy assessment dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung adequacy assessment") dan subbab berikutnya ("Sejarah singkat pemahaman tentang adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar adequacy assessment dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian pertanyaan terbuka seputar adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang adequacy assessment dalam pertanyaan terbuka seputar adequacy assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar adequacy assessment. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait adequacy assessment") dan subbab berikutnya ("Sintesis sementara mengenai adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai adequacy assessment", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar adequacy assessment dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai adequacy assessment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adequacy assessment secara tepat dalam rangkaian pertanyaan terbuka seputar adequacy assessment. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adequacy assessment tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai adequacy assessment dalam pertanyaan terbuka seputar adequacy assessment</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adequacy assessment dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — adequacy assessment — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar adequacy assessment, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adequacy assessment bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adequacy assessment dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar adequacy assessment diambil kasus yang memuat adequacy assessment, lalu adequacy assessment dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adequacy assessment dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adequacy assessment harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar adequacy assessment. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang adequacy assessment") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang adequacy assessment" sebagai bekal masuk; tanpa bekal itu, adequacy assessment kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar adequacy assessment untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang loss of Load Expectation (LOLE)". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar adequacy assessment dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Batas keabsahan uraian tentang loss of Load Expectation (LOLE)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar loss of Load Expectation (LOLE); Bukti, data, dan contoh pendukung loss of Load Expectation (LOLE); Penerapan loss of Load Expectation (LOLE) pada kasus nyata; Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang loss of Load Expectation (LOLE) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian batas keabsahan uraian tentang loss of Load Expectation (LOLE). Pada akhir subbab, pembaca sanggup membedakan loss of Load Expectation (LOLE) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE)</li>
    <li>Pokok hubungan dasar loss of Load Expectation (LOLE) pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loss of Load Expectation (LOLE), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — loss of Load Expectation (LOLE) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang loss of Load Expectation (LOLE), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loss of Load Expectation (LOLE).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loss of Load Expectation (LOLE), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang loss of Load Expectation (LOLE) yang memuat loss of Load Expectation (LOLE): diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada loss of Load Expectation (LOLE) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loss of Load Expectation (LOLE) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loss of Load Expectation (LOLE), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loss of Load Expectation (LOLE) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang loss of Load Expectation (LOLE). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada loss of Load Expectation (LOLE) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian batas keabsahan uraian tentang loss of Load Expectation (LOLE). Pada akhir subbab, pembaca sanggup membedakan loss of Load Expectation (LOLE) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung loss of Load Expectation (LOLE) pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loss of Load Expectation (LOLE) dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — loss of Load Expectation (LOLE) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loss of Load Expectation (LOLE) bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loss of Load Expectation (LOLE) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang loss of Load Expectation (LOLE) diambil kasus yang memuat loss of Load Expectation (LOLE), lalu loss of Load Expectation (LOLE) dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loss of Load Expectation (LOLE) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loss of Load Expectation (LOLE) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang loss of Load Expectation (LOLE) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loss of Load Expectation (LOLE)") dan subbab berikutnya ("Penerapan loss of Load Expectation (LOLE) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan loss of Load Expectation (LOLE) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang loss of Load Expectation (LOLE) dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan loss of Load Expectation (LOLE) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian batas keabsahan uraian tentang loss of Load Expectation (LOLE). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loss of Load Expectation (LOLE) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan loss of Load Expectation (LOLE) pada kasus nyata dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE)</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loss of Load Expectation (LOLE) sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — loss of Load Expectation (LOLE) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loss of Load Expectation (LOLE) diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loss of Load Expectation (LOLE) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loss of Load Expectation (LOLE) dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada loss of Load Expectation (LOLE), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loss of Load Expectation (LOLE) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loss of Load Expectation (LOLE) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung loss of Load Expectation (LOLE)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loss of Load Expectation (LOLE) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loss of Load Expectation (LOLE) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian batas keabsahan uraian tentang loss of Load Expectation (LOLE). Pada akhir subbab, pembaca sanggup membedakan loss of Load Expectation (LOLE) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai loss of Load Expectation (LOLE) dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE)</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loss of Load Expectation (LOLE) sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — loss of Load Expectation (LOLE) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang loss of Load Expectation (LOLE), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loss of Load Expectation (LOLE) diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loss of Load Expectation (LOLE) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loss of Load Expectation (LOLE) dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada loss of Load Expectation (LOLE), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loss of Load Expectation (LOLE) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loss of Load Expectation (LOLE) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Penerapan loss of Load Expectation (LOLE) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan loss of Load Expectation (LOLE) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loss of Load Expectation (LOLE) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loss of Load Expectation (LOLE) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian batas keabsahan uraian tentang loss of Load Expectation (LOLE). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loss of Load Expectation (LOLE) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loss of Load Expectation (LOLE) dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE)</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loss of Load Expectation (LOLE) dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — loss of Load Expectation (LOLE) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang loss of Load Expectation (LOLE), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loss of Load Expectation (LOLE) bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loss of Load Expectation (LOLE) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang loss of Load Expectation (LOLE) diambil kasus yang memuat loss of Load Expectation (LOLE), lalu loss of Load Expectation (LOLE) dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loss of Load Expectation (LOLE) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loss of Load Expectation (LOLE) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang loss of Load Expectation (LOLE) dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian batas keabsahan uraian tentang loss of Load Expectation (LOLE). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loss of Load Expectation (LOLE) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE) dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE)</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loss of Load Expectation (LOLE) sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (loss of Load Expectation (LOLE)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang loss of Load Expectation (LOLE) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loss of Load Expectation (LOLE) diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loss of Load Expectation (LOLE) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loss of Load Expectation (LOLE) dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada loss of Load Expectation (LOLE), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loss of Load Expectation (LOLE) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loss of Load Expectation (LOLE) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loss of Load Expectation (LOLE)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam loss of Load Expectation (LOLE)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loss of Load Expectation (LOLE) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loss of Load Expectation (LOLE) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam loss of Load Expectation (LOLE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loss of Load Expectation (LOLE) secara tepat dalam rangkaian batas keabsahan uraian tentang loss of Load Expectation (LOLE). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loss of Load Expectation (LOLE) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam loss of Load Expectation (LOLE) dalam batas keabsahan uraian tentang loss of Load Expectation (LOLE)</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loss of Load Expectation (LOLE), dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — loss of Load Expectation (LOLE) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang loss of Load Expectation (LOLE), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loss of Load Expectation (LOLE).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loss of Load Expectation (LOLE), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang loss of Load Expectation (LOLE) yang memuat loss of Load Expectation (LOLE): diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada loss of Load Expectation (LOLE) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loss of Load Expectation (LOLE) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loss of Load Expectation (LOLE), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang loss of Load Expectation (LOLE) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan loss of Load Expectation (LOLE)" sebagai bekal masuk; tanpa bekal itu, loss of Load Expectation (LOLE) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang loss of Load Expectation (LOLE) untuk dipakai pada bab berikutnya, "Mekanisme di balik IEEE 1366 indices". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Mekanisme di balik IEEE 1366 indices</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian IEEE 1366 indices dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung IEEE 1366 indices; Penerapan IEEE 1366 indices pada kasus nyata; Batas keabsahan dan kegagalan model IEEE 1366 indices. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik IEEE 1366 indices sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian mekanisme di balik IEEE 1366 indices. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 1366 indices — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IEEE 1366 indices dalam mekanisme di balik IEEE 1366 indices</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (IEEE 1366 indices) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik IEEE 1366 indices umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik IEEE 1366 indices. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IEEE 1366 indices meletakkan bekal bagi seluruh rangkaian mekanisme di balik IEEE 1366 indices. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian mekanisme di balik IEEE 1366 indices. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 1366 indices — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik IEEE 1366 indices</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung IEEE 1366 indices pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IEEE 1366 indices sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — IEEE 1366 indices — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik IEEE 1366 indices, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IEEE 1366 indices diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IEEE 1366 indices pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IEEE 1366 indices dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada IEEE 1366 indices, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IEEE 1366 indices yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IEEE 1366 indices dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan IEEE 1366 indices pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian IEEE 1366 indices dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan IEEE 1366 indices pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IEEE 1366 indices sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan IEEE 1366 indices pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian mekanisme di balik IEEE 1366 indices. Pada akhir subbab, pembaca sanggup membedakan IEEE 1366 indices dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik IEEE 1366 indices.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IEEE 1366 indices pada kasus nyata dalam mekanisme di balik IEEE 1366 indices</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 1366 indices dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — IEEE 1366 indices — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik IEEE 1366 indices. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 1366 indices bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 1366 indices dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik IEEE 1366 indices diambil kasus yang memuat IEEE 1366 indices, lalu IEEE 1366 indices dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 1366 indices dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 1366 indices harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik IEEE 1366 indices. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung IEEE 1366 indices") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik IEEE 1366 indices dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IEEE 1366 indices, kekeliruan khas pembaca adalah tertukar antara IEEE 1366 indices dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian mekanisme di balik IEEE 1366 indices. Pada akhir subbab, pembaca sanggup membedakan IEEE 1366 indices dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik IEEE 1366 indices.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik IEEE 1366 indices</li>
    <li>Pokok kegagalan model IEEE 1366 indices pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 1366 indices, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — IEEE 1366 indices — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik IEEE 1366 indices. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 1366 indices.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 1366 indices, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik IEEE 1366 indices yang memuat IEEE 1366 indices: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada IEEE 1366 indices baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 1366 indices diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 1366 indices, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik IEEE 1366 indices dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan IEEE 1366 indices pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan IEEE 1366 indices pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian mekanisme di balik IEEE 1366 indices. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IEEE 1366 indices dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IEEE 1366 indices dalam mekanisme di balik IEEE 1366 indices</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 1366 indices dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — IEEE 1366 indices — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik IEEE 1366 indices. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 1366 indices bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 1366 indices dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik IEEE 1366 indices diambil kasus yang memuat IEEE 1366 indices, lalu IEEE 1366 indices dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 1366 indices dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 1366 indices harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik IEEE 1366 indices. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IEEE 1366 indices") dan subbab berikutnya ("Sintesis sementara mengenai IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai IEEE 1366 indices", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik IEEE 1366 indices dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai IEEE 1366 indices</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 1366 indices secara tepat dalam rangkaian mekanisme di balik IEEE 1366 indices. Pada akhir subbab, pembaca sanggup membedakan IEEE 1366 indices dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik IEEE 1366 indices.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai IEEE 1366 indices dalam mekanisme di balik IEEE 1366 indices</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IEEE 1366 indices sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — IEEE 1366 indices — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik IEEE 1366 indices. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IEEE 1366 indices diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IEEE 1366 indices pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IEEE 1366 indices dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada IEEE 1366 indices, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IEEE 1366 indices yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IEEE 1366 indices dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik IEEE 1366 indices. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IEEE 1366 indices") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait IEEE 1366 indices" sebagai bekal masuk; tanpa bekal itu, IEEE 1366 indices kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik IEEE 1366 indices untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IEEE 1366 indices sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Reliability Assessment: LOLE dan EENS" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Analisis Sistem Tenaga. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: reliability Assessment: LOLE dan EENS dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
