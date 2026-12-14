<h1>Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Load flow equations; Jacobian matrix; Newton-Raphson iteration; Gauss-Seidel; PQ/PV/Slack bus; convergence criteria. TIDAK membahas optimal power flow (dibahas di Buku 04, rumpun Analisis Sistem Tenaga)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel untuk dipakai pada bab berikutnya, "Model teoretis untuk load flow equations". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Model teoretis untuk load flow equations</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar load flow equations; Bukti, data, dan contoh pendukung load flow equations; Pertanyaan terbuka terkait load flow equations; Sejarah singkat pemahaman tentang load flow equations. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk load flow equations sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian model teoretis untuk load flow equations. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai load flow equations — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk load flow equations</li>
    <li>Pokok hubungan dasar load flow equations pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: load flow equations dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — load flow equations — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk load flow equations, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada load flow equations bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal load flow equations dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk load flow equations diambil kasus yang memuat load flow equations, lalu load flow equations dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data load flow equations dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga load flow equations harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk load flow equations. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, load flow equations meletakkan bekal bagi seluruh rangkaian model teoretis untuk load flow equations. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk load flow equations dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada load flow equations, kekeliruan khas pembaca adalah tertukar antara load flow equations dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian model teoretis untuk load flow equations. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok load flow equations tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk load flow equations</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung load flow equations pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah load flow equations, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — load flow equations — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk load flow equations. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks load flow equations.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada load flow equations, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk load flow equations yang memuat load flow equations: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada load flow equations baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada load flow equations diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada load flow equations, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar load flow equations") dan subbab berikutnya ("Pertanyaan terbuka terkait load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian model teoretis untuk load flow equations. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok load flow equations tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait load flow equations dalam model teoretis untuk load flow equations</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti load flow equations sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — load flow equations — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk load flow equations, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur load flow equations diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi load flow equations pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus load flow equations dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada load flow equations, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data load flow equations yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang load flow equations dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung load flow equations") dan subbab berikutnya ("Sejarah singkat pemahaman tentang load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil load flow equations sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian model teoretis untuk load flow equations. Pada akhir subbab, pembaca sanggup membedakan load flow equations dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk load flow equations.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang load flow equations dalam model teoretis untuk load flow equations</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: load flow equations dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (load flow equations) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk load flow equations umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada load flow equations bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal load flow equations dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk load flow equations diambil kasus yang memuat load flow equations, lalu load flow equations dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data load flow equations dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga load flow equations harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk load flow equations. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait load flow equations") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk load flow equations dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian model teoretis untuk load flow equations. Pada akhir subbab, pembaca sanggup membedakan load flow equations dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk load flow equations.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan load flow equations dalam model teoretis untuk load flow equations</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: load flow equations dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — load flow equations — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk load flow equations, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada load flow equations bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal load flow equations dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk load flow equations diambil kasus yang memuat load flow equations, lalu load flow equations dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data load flow equations dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga load flow equations harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk load flow equations. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang load flow equations") dan subbab berikutnya ("Sintesis sementara mengenai load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk load flow equations dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada load flow equations, kekeliruan khas pembaca adalah tertukar antara load flow equations dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian model teoretis untuk load flow equations. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai load flow equations — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai load flow equations dalam model teoretis untuk load flow equations</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah load flow equations, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — load flow equations — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk load flow equations, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks load flow equations.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada load flow equations, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk load flow equations yang memuat load flow equations: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada load flow equations baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada load flow equations diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada load flow equations, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk load flow equations. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk load flow equations untuk dipakai pada bab berikutnya, "PQ/PV/Slack bus". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: PQ/PV/Slack bus</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PQ/PV/Slack bus; Pertanyaan terbuka terkait PQ/PV/Slack bus; Teknik pengukuran yang terkait dengan PQ/PV/Slack bus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan PQ/PV/Slack bus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian PQ/PV/Slack bus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PQ/PV/Slack bus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PQ/PV/Slack bus, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PQ/PV/Slack bus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PQ/PV/Slack bus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang PQ/PV/Slack bus yang memuat PQ/PV/Slack bus: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada PQ/PV/Slack bus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PQ/PV/Slack bus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PQ/PV/Slack bus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam PQ/PV/Slack bus. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PQ/PV/Slack bus meletakkan bekal bagi seluruh rangkaian PQ/PV/Slack bus. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian PQ/PV/Slack bus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PQ/PV/Slack bus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam PQ/PV/Slack bus</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PQ/PV/Slack bus sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PQ/PV/Slack bus diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PQ/PV/Slack bus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PQ/PV/Slack bus dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada PQ/PV/Slack bus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PQ/PV/Slack bus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PQ/PV/Slack bus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PQ/PV/Slack bus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian PQ/PV/Slack bus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PQ/PV/Slack bus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PQ/PV/Slack bus dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PQ/PV/Slack bus bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PQ/PV/Slack bus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi PQ/PV/Slack bus diambil kasus yang memuat PQ/PV/Slack bus, lalu PQ/PV/Slack bus dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PQ/PV/Slack bus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PQ/PV/Slack bus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam PQ/PV/Slack bus. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan PQ/PV/Slack bus dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian PQ/PV/Slack bus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PQ/PV/Slack bus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PQ/PV/Slack bus, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PQ/PV/Slack bus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PQ/PV/Slack bus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang PQ/PV/Slack bus yang memuat PQ/PV/Slack bus: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada PQ/PV/Slack bus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PQ/PV/Slack bus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PQ/PV/Slack bus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PQ/PV/Slack bus") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PQ/PV/Slack bus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian PQ/PV/Slack bus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PQ/PV/Slack bus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PQ/PV/Slack bus sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (PQ/PV/Slack bus) diurai lebih dulu, sebab kekeliruan pada PQ/PV/Slack bus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PQ/PV/Slack bus diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PQ/PV/Slack bus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PQ/PV/Slack bus dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada PQ/PV/Slack bus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PQ/PV/Slack bus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PQ/PV/Slack bus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam PQ/PV/Slack bus. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PQ/PV/Slack bus") dan subbab berikutnya ("Sintesis sementara mengenai PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PQ/PV/Slack bus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian PQ/PV/Slack bus. Pada akhir subbab, pembaca sanggup membedakan PQ/PV/Slack bus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam PQ/PV/Slack bus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PQ/PV/Slack bus dalam PQ/PV/Slack bus</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PQ/PV/Slack bus sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — PQ/PV/Slack bus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di PQ/PV/Slack bus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PQ/PV/Slack bus diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PQ/PV/Slack bus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PQ/PV/Slack bus dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada PQ/PV/Slack bus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PQ/PV/Slack bus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PQ/PV/Slack bus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam PQ/PV/Slack bus. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal PQ/PV/Slack bus untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan newton-Raphson iteration". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PQ/PV/Slack bus sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan newton-Raphson iteration</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme newton-Raphson iteration langkah demi langkah; Bukti, data, dan contoh pendukung newton-Raphson iteration; Penerapan newton-Raphson iteration pada kasus nyata; Batas keabsahan dan kegagalan model newton-Raphson iteration. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan newton-Raphson iteration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme newton-Raphson iteration langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian contoh penerapan gagasan newton-Raphson iteration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok newton-Raphson iteration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme newton-Raphson iteration langkah demi langkah dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, newton-Raphson iteration meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan newton-Raphson iteration. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada newton-Raphson iteration ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian contoh penerapan gagasan newton-Raphson iteration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai newton-Raphson iteration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (newton-Raphson iteration) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan newton-Raphson iteration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme newton-Raphson iteration langkah demi langkah") dan subbab berikutnya ("Penerapan newton-Raphson iteration pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme newton-Raphson iteration langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan newton-Raphson iteration pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan newton-Raphson iteration dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan newton-Raphson iteration pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian contoh penerapan gagasan newton-Raphson iteration. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil newton-Raphson iteration dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan newton-Raphson iteration pada kasus nyata dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (newton-Raphson iteration) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan newton-Raphson iteration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") dan subbab berikutnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan newton-Raphson iteration dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada newton-Raphson iteration, kekeliruan khas pembaca adalah tertukar antara newton-Raphson iteration dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian contoh penerapan gagasan newton-Raphson iteration. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil newton-Raphson iteration dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Pokok kegagalan model newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (newton-Raphson iteration) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan newton-Raphson iteration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan newton-Raphson iteration pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan newton-Raphson iteration pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian contoh penerapan gagasan newton-Raphson iteration. Pada akhir subbab, pembaca sanggup membedakan newton-Raphson iteration dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan newton-Raphson iteration.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang newton-Raphson iteration dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian contoh penerapan gagasan newton-Raphson iteration. Pada akhir subbab, pembaca sanggup membedakan newton-Raphson iteration dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan newton-Raphson iteration.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan newton-Raphson iteration dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang newton-Raphson iteration") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada newton-Raphson iteration ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian contoh penerapan gagasan newton-Raphson iteration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok newton-Raphson iteration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam newton-Raphson iteration dalam contoh penerapan gagasan newton-Raphson iteration</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan newton-Raphson iteration. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan newton-Raphson iteration untuk dipakai pada bab berikutnya, "Teknik analisis terkait load flow equations". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait load flow equations</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar load flow equations; Bukti, data, dan contoh pendukung load flow equations; Sejarah singkat pemahaman tentang load flow equations; Teknik pengukuran yang terkait dengan load flow equations. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait load flow equations sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian teknik analisis terkait load flow equations. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok load flow equations tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait load flow equations</li>
    <li>Pokok hubungan dasar load flow equations pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti load flow equations sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — load flow equations — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait load flow equations, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur load flow equations diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi load flow equations pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus load flow equations dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada load flow equations, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data load flow equations yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang load flow equations dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait load flow equations. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, load flow equations meletakkan bekal bagi seluruh rangkaian teknik analisis terkait load flow equations. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil load flow equations sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada load flow equations rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait load flow equations. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian teknik analisis terkait load flow equations. Pada akhir subbab, pembaca sanggup membedakan load flow equations dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait load flow equations.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait load flow equations</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung load flow equations pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti load flow equations sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — load flow equations — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait load flow equations. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur load flow equations diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi load flow equations pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus load flow equations dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada load flow equations, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data load flow equations yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang load flow equations dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar load flow equations") dan subbab berikutnya ("Sejarah singkat pemahaman tentang load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil load flow equations sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian teknik analisis terkait load flow equations. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok load flow equations tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang load flow equations dalam teknik analisis terkait load flow equations</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah load flow equations, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — load flow equations — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait load flow equations, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks load flow equations.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada load flow equations, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait load flow equations yang memuat load flow equations: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada load flow equations baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada load flow equations diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada load flow equations, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait load flow equations. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung load flow equations") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian teknik analisis terkait load flow equations. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok load flow equations tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan load flow equations dalam teknik analisis terkait load flow equations</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah load flow equations, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — load flow equations — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait load flow equations, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks load flow equations.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada load flow equations, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait load flow equations yang memuat load flow equations: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada load flow equations baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada load flow equations diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada load flow equations, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang load flow equations") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada load flow equations ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian teknik analisis terkait load flow equations. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai load flow equations — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam load flow equations dalam teknik analisis terkait load flow equations</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: load flow equations dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (load flow equations) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait load flow equations umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada load flow equations bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal load flow equations dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait load flow equations diambil kasus yang memuat load flow equations, lalu load flow equations dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data load flow equations dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga load flow equations harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait load flow equations. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait load flow equations untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan PQ/PV/Slack bus". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait load flow equations dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan PQ/PV/Slack bus</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PQ/PV/Slack bus; Penerapan PQ/PV/Slack bus pada kasus nyata; Batas keabsahan dan kegagalan model PQ/PV/Slack bus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan PQ/PV/Slack bus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian contoh penerapan gagasan PQ/PV/Slack bus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PQ/PV/Slack bus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PQ/PV/Slack bus dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PQ/PV/Slack bus sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PQ/PV/Slack bus diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PQ/PV/Slack bus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PQ/PV/Slack bus dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada PQ/PV/Slack bus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PQ/PV/Slack bus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PQ/PV/Slack bus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PQ/PV/Slack bus meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan PQ/PV/Slack bus. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PQ/PV/Slack bus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian contoh penerapan gagasan PQ/PV/Slack bus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PQ/PV/Slack bus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PQ/PV/Slack bus, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PQ/PV/Slack bus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PQ/PV/Slack bus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PQ/PV/Slack bus yang memuat PQ/PV/Slack bus: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada PQ/PV/Slack bus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PQ/PV/Slack bus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PQ/PV/Slack bus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PQ/PV/Slack bus. Ruang subbab sebelumnya ("Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan PQ/PV/Slack bus pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PQ/PV/Slack bus dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan PQ/PV/Slack bus pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan PQ/PV/Slack bus pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian contoh penerapan gagasan PQ/PV/Slack bus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PQ/PV/Slack bus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PQ/PV/Slack bus pada kasus nyata dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PQ/PV/Slack bus, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (PQ/PV/Slack bus) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan PQ/PV/Slack bus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PQ/PV/Slack bus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PQ/PV/Slack bus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PQ/PV/Slack bus yang memuat PQ/PV/Slack bus: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada PQ/PV/Slack bus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PQ/PV/Slack bus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PQ/PV/Slack bus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PQ/PV/Slack bus. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PQ/PV/Slack bus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian contoh penerapan gagasan PQ/PV/Slack bus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PQ/PV/Slack bus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Pokok kegagalan model PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PQ/PV/Slack bus sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PQ/PV/Slack bus diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PQ/PV/Slack bus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PQ/PV/Slack bus dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada PQ/PV/Slack bus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PQ/PV/Slack bus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PQ/PV/Slack bus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PQ/PV/Slack bus. Ruang subbab sebelumnya ("Penerapan PQ/PV/Slack bus pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PQ/PV/Slack bus pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PQ/PV/Slack bus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian contoh penerapan gagasan PQ/PV/Slack bus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PQ/PV/Slack bus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PQ/PV/Slack bus dalam contoh penerapan gagasan PQ/PV/Slack bus</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PQ/PV/Slack bus sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (PQ/PV/Slack bus) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan PQ/PV/Slack bus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PQ/PV/Slack bus diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PQ/PV/Slack bus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PQ/PV/Slack bus dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada PQ/PV/Slack bus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PQ/PV/Slack bus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PQ/PV/Slack bus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan PQ/PV/Slack bus untuk dipakai pada bab berikutnya, "Bukti dan data mengenai gauss-Seidel". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PQ/PV/Slack bus sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bukti dan data mengenai gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar gauss-Seidel; Mekanisme gauss-Seidel langkah demi langkah; Salah tafsir yang lazim mengenai gauss-Seidel; Pertanyaan terbuka terkait gauss-Seidel. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian bukti dan data mengenai gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Pokok hubungan dasar gauss-Seidel pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme gauss-Seidel langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gauss-Seidel meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai gauss-Seidel. Ke depan, hasilnya diteruskan ke "Mekanisme gauss-Seidel langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gauss-Seidel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai gauss-Seidel. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ETAP mensimulasikan aliran beban dan hubung singkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme gauss-Seidel langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian bukti dan data mengenai gauss-Seidel. Pada akhir subbab, pembaca sanggup membedakan gauss-Seidel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai gauss-Seidel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gauss-Seidel langkah demi langkah dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai gauss-Seidel. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gauss-Seidel") dan subbab berikutnya ("Salah tafsir yang lazim mengenai gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai gauss-Seidel dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gauss-Seidel, kekeliruan khas pembaca adalah tertukar antara gauss-Seidel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian bukti dan data mengenai gauss-Seidel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gauss-Seidel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gauss-Seidel dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gauss-Seidel, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gauss-Seidel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gauss-Seidel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai gauss-Seidel yang memuat gauss-Seidel: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada gauss-Seidel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gauss-Seidel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gauss-Seidel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai gauss-Seidel. Ruang subbab sebelumnya ("Mekanisme gauss-Seidel langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme gauss-Seidel langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gauss-Seidel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian bukti dan data mengenai gauss-Seidel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gauss-Seidel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gauss-Seidel dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gauss-Seidel") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai gauss-Seidel dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian bukti dan data mengenai gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gauss-Seidel dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gauss-Seidel, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gauss-Seidel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gauss-Seidel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai gauss-Seidel yang memuat gauss-Seidel: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada gauss-Seidel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gauss-Seidel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gauss-Seidel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai gauss-Seidel. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gauss-Seidel") dan subbab berikutnya ("Sintesis sementara mengenai gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gauss-Seidel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian bukti dan data mengenai gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gauss-Seidel dalam bukti dan data mengenai gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai gauss-Seidel. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai gauss-Seidel untuk dipakai pada bab berikutnya, "Teknik analisis terkait newton-Raphson iteration". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teknik analisis terkait newton-Raphson iteration</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar newton-Raphson iteration; Mekanisme newton-Raphson iteration langkah demi langkah; Bukti, data, dan contoh pendukung newton-Raphson iteration; Penerapan newton-Raphson iteration pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait newton-Raphson iteration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian teknik analisis terkait newton-Raphson iteration. Pada akhir subbab, pembaca sanggup membedakan newton-Raphson iteration dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait newton-Raphson iteration.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Pokok hubungan dasar newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait newton-Raphson iteration. Ruang subbab berikutnya ("Mekanisme newton-Raphson iteration langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, newton-Raphson iteration meletakkan bekal bagi seluruh rangkaian teknik analisis terkait newton-Raphson iteration. Ke depan, hasilnya diteruskan ke "Mekanisme newton-Raphson iteration langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait newton-Raphson iteration dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada newton-Raphson iteration, kekeliruan khas pembaca adalah tertukar antara newton-Raphson iteration dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme newton-Raphson iteration langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian teknik analisis terkait newton-Raphson iteration. Pada akhir subbab, pembaca sanggup membedakan newton-Raphson iteration dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait newton-Raphson iteration.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme newton-Raphson iteration langkah demi langkah dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar newton-Raphson iteration") dan subbab berikutnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada newton-Raphson iteration ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian teknik analisis terkait newton-Raphson iteration. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil newton-Raphson iteration dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (newton-Raphson iteration) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait newton-Raphson iteration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait newton-Raphson iteration. Ruang subbab sebelumnya ("Mekanisme newton-Raphson iteration langkah demi langkah") dan subbab berikutnya ("Penerapan newton-Raphson iteration pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme newton-Raphson iteration langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan newton-Raphson iteration pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait newton-Raphson iteration dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan newton-Raphson iteration pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian teknik analisis terkait newton-Raphson iteration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok newton-Raphson iteration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan newton-Raphson iteration pada kasus nyata dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (newton-Raphson iteration) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait newton-Raphson iteration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait newton-Raphson iteration. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") dan subbab berikutnya ("Pertanyaan terbuka terkait newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait newton-Raphson iteration dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada newton-Raphson iteration, kekeliruan khas pembaca adalah tertukar antara newton-Raphson iteration dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian teknik analisis terkait newton-Raphson iteration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai newton-Raphson iteration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait newton-Raphson iteration dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait newton-Raphson iteration. Ruang subbab sebelumnya ("Penerapan newton-Raphson iteration pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan newton-Raphson iteration pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian teknik analisis terkait newton-Raphson iteration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai newton-Raphson iteration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan newton-Raphson iteration dalam teknik analisis terkait newton-Raphson iteration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait newton-Raphson iteration untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami jacobian matrix". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada newton-Raphson iteration ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Perbandingan pendekatan dalam memahami jacobian matrix</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar jacobian matrix; Mekanisme jacobian matrix langkah demi langkah; Salah tafsir yang lazim mengenai jacobian matrix; Teknik pengukuran yang terkait dengan jacobian matrix. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami jacobian matrix sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jacobian matrix. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jacobian matrix — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Pokok hubungan dasar jacobian matrix pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jacobian matrix sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (jacobian matrix) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami jacobian matrix umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jacobian matrix diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jacobian matrix pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jacobian matrix dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada jacobian matrix, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jacobian matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jacobian matrix dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami jacobian matrix. Ruang subbab berikutnya ("Mekanisme jacobian matrix langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jacobian matrix meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami jacobian matrix. Ke depan, hasilnya diteruskan ke "Mekanisme jacobian matrix langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jacobian matrix sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada jacobian matrix rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami jacobian matrix. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme jacobian matrix langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jacobian matrix. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jacobian matrix dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme jacobian matrix langkah demi langkah dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jacobian matrix, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jacobian matrix.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jacobian matrix, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami jacobian matrix yang memuat jacobian matrix: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada jacobian matrix baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jacobian matrix diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jacobian matrix, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami jacobian matrix dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar jacobian matrix") dan subbab berikutnya ("Salah tafsir yang lazim mengenai jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada jacobian matrix ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jacobian matrix. Pada akhir subbab, pembaca sanggup membedakan jacobian matrix dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami jacobian matrix.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai jacobian matrix dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jacobian matrix, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — jacobian matrix — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami jacobian matrix. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jacobian matrix.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jacobian matrix, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami jacobian matrix yang memuat jacobian matrix: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada jacobian matrix baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jacobian matrix diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jacobian matrix, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami jacobian matrix dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme jacobian matrix langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme jacobian matrix langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada jacobian matrix ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jacobian matrix. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jacobian matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan jacobian matrix dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jacobian matrix, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jacobian matrix.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jacobian matrix, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami jacobian matrix yang memuat jacobian matrix: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada jacobian matrix baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jacobian matrix diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jacobian matrix, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami jacobian matrix dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai jacobian matrix") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada jacobian matrix ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jacobian matrix. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jacobian matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam jacobian matrix dalam perbandingan pendekatan dalam memahami jacobian matrix</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jacobian matrix sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jacobian matrix diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jacobian matrix pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jacobian matrix dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada jacobian matrix, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jacobian matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jacobian matrix dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami jacobian matrix. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami jacobian matrix untuk dipakai pada bab berikutnya, "Gauss-Seidel". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jacobian matrix sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar gauss-Seidel; Bukti, data, dan contoh pendukung gauss-Seidel; Penerapan gauss-Seidel pada kasus nyata; Batas keabsahan dan kegagalan model gauss-Seidel. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gauss-Seidel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam gauss-Seidel</li>
    <li>Pokok hubungan dasar gauss-Seidel pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gauss-Seidel. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gauss-Seidel meletakkan bekal bagi seluruh rangkaian gauss-Seidel. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gauss-Seidel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gauss-Seidel. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian gauss-Seidel. Pada akhir subbab, pembaca sanggup membedakan gauss-Seidel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gauss-Seidel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam gauss-Seidel</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gauss-Seidel pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — gauss-Seidel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gauss-Seidel. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gauss-Seidel") dan subbab berikutnya ("Penerapan gauss-Seidel pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan gauss-Seidel pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan gauss-Seidel dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan gauss-Seidel pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian gauss-Seidel. Pada akhir subbab, pembaca sanggup membedakan gauss-Seidel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gauss-Seidel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gauss-Seidel pada kasus nyata dalam gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gauss-Seidel. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gauss-Seidel") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan gauss-Seidel dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gauss-Seidel, kekeliruan khas pembaca adalah tertukar antara gauss-Seidel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian gauss-Seidel. Pada akhir subbab, pembaca sanggup membedakan gauss-Seidel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gauss-Seidel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam gauss-Seidel</li>
    <li>Pokok kegagalan model gauss-Seidel pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gauss-Seidel. Ruang subbab sebelumnya ("Penerapan gauss-Seidel pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan gauss-Seidel pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gauss-Seidel dalam gauss-Seidel</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gauss-Seidel. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gauss-Seidel untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang jacobian matrix". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan gauss-Seidel dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Batas keabsahan uraian tentang jacobian matrix</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian jacobian matrix dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung jacobian matrix; Batas keabsahan dan kegagalan model jacobian matrix; Salah tafsir yang lazim mengenai jacobian matrix. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang jacobian matrix sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian jacobian matrix dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian batas keabsahan uraian tentang jacobian matrix. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jacobian matrix dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian jacobian matrix dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jacobian matrix sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jacobian matrix diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jacobian matrix pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jacobian matrix dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada jacobian matrix, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jacobian matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jacobian matrix dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jacobian matrix meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang jacobian matrix. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jacobian matrix sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian batas keabsahan uraian tentang jacobian matrix. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jacobian matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung jacobian matrix pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jacobian matrix dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jacobian matrix bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jacobian matrix dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang jacobian matrix diambil kasus yang memuat jacobian matrix, lalu jacobian matrix dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jacobian matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jacobian matrix harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang jacobian matrix dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian jacobian matrix dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian jacobian matrix dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang jacobian matrix dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian batas keabsahan uraian tentang jacobian matrix. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jacobian matrix dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Pokok kegagalan model jacobian matrix pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jacobian matrix sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (jacobian matrix) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang jacobian matrix umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jacobian matrix diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jacobian matrix pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jacobian matrix dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada jacobian matrix, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jacobian matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jacobian matrix dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung jacobian matrix") dan subbab berikutnya ("Salah tafsir yang lazim mengenai jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jacobian matrix sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian batas keabsahan uraian tentang jacobian matrix. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jacobian matrix dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai jacobian matrix dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jacobian matrix sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jacobian matrix diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jacobian matrix pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jacobian matrix dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada jacobian matrix, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jacobian matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jacobian matrix dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model jacobian matrix") dan subbab berikutnya ("Pertanyaan terbuka terkait jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jacobian matrix sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada jacobian matrix rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang jacobian matrix. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ETAP mensimulasikan aliran beban dan hubung singkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian batas keabsahan uraian tentang jacobian matrix. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jacobian matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait jacobian matrix dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jacobian matrix, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — jacobian matrix — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang jacobian matrix. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jacobian matrix.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jacobian matrix, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang jacobian matrix yang memuat jacobian matrix: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada jacobian matrix baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jacobian matrix diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jacobian matrix, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai jacobian matrix") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian batas keabsahan uraian tentang jacobian matrix. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jacobian matrix dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jacobian matrix dalam batas keabsahan uraian tentang jacobian matrix</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jacobian matrix dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jacobian matrix bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jacobian matrix dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang jacobian matrix diambil kasus yang memuat jacobian matrix, lalu jacobian matrix dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jacobian matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jacobian matrix harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang jacobian matrix. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang jacobian matrix untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang convergence criteria". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang jacobian matrix dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sejarah perkembangan pemahaman tentang convergence criteria</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme convergence criteria langkah demi langkah; Bukti, data, dan contoh pendukung convergence criteria; Penerapan convergence criteria pada kasus nyata; Teknik pengukuran yang terkait dengan convergence criteria. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang convergence criteria sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme convergence criteria langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang convergence criteria. Pada akhir subbab, pembaca sanggup membedakan convergence criteria dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang convergence criteria.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme convergence criteria langkah demi langkah dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: convergence criteria dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — convergence criteria — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang convergence criteria. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada convergence criteria bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal convergence criteria dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang convergence criteria diambil kasus yang memuat convergence criteria, lalu convergence criteria dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data convergence criteria dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga convergence criteria harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang convergence criteria. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, convergence criteria meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang convergence criteria. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang convergence criteria dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada convergence criteria, kekeliruan khas pembaca adalah tertukar antara convergence criteria dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang convergence criteria. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil convergence criteria dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung convergence criteria pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (convergence criteria) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang convergence criteria umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang convergence criteria yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang convergence criteria. Ruang subbab sebelumnya ("Mekanisme convergence criteria langkah demi langkah") dan subbab berikutnya ("Penerapan convergence criteria pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme convergence criteria langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan convergence criteria pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan convergence criteria pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang convergence criteria. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai convergence criteria — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan convergence criteria pada kasus nyata dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: convergence criteria dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — convergence criteria — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang convergence criteria. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada convergence criteria bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal convergence criteria dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang convergence criteria diambil kasus yang memuat convergence criteria, lalu convergence criteria dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data convergence criteria dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga convergence criteria harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang convergence criteria. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung convergence criteria") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang convergence criteria dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada convergence criteria, kekeliruan khas pembaca adalah tertukar antara convergence criteria dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang convergence criteria. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil convergence criteria dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan convergence criteria dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — convergence criteria — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang convergence criteria, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang convergence criteria yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan convergence criteria pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan convergence criteria pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada convergence criteria ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang convergence criteria. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok convergence criteria tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai convergence criteria dalam sejarah perkembangan pemahaman tentang convergence criteria</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — convergence criteria — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang convergence criteria. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang convergence criteria yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang convergence criteria. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang convergence criteria untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada load flow equations". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Besaran dan hubungan kunci pada load flow equations</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian load flow equations dan kedudukannya dalam bab ini; Penerapan load flow equations pada kasus nyata; Pertanyaan terbuka terkait load flow equations; Teknik pengukuran yang terkait dengan load flow equations. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada load flow equations sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian load flow equations dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian besaran dan hubungan kunci pada load flow equations. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai load flow equations — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian load flow equations dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti load flow equations sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — load flow equations — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada load flow equations. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur load flow equations diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi load flow equations pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus load flow equations dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada load flow equations, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data load flow equations yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang load flow equations dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada load flow equations. Ruang subbab berikutnya ("Penerapan load flow equations pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, load flow equations meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada load flow equations. Ke depan, hasilnya diteruskan ke "Penerapan load flow equations pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil load flow equations sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan load flow equations pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian besaran dan hubungan kunci pada load flow equations. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok load flow equations tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan load flow equations pada kasus nyata dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: load flow equations dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — load flow equations — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada load flow equations. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada load flow equations bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal load flow equations dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada load flow equations diambil kasus yang memuat load flow equations, lalu load flow equations dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data load flow equations dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga load flow equations harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian load flow equations dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian load flow equations dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada load flow equations dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada load flow equations, kekeliruan khas pembaca adalah tertukar antara load flow equations dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian besaran dan hubungan kunci pada load flow equations. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil load flow equations dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait load flow equations dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti load flow equations sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — load flow equations — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada load flow equations, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur load flow equations diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi load flow equations pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus load flow equations dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada load flow equations, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data load flow equations yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang load flow equations dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada load flow equations. Ruang subbab sebelumnya ("Penerapan load flow equations pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan load flow equations pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil load flow equations sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian besaran dan hubungan kunci pada load flow equations. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil load flow equations dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan load flow equations dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti load flow equations sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — load flow equations — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada load flow equations. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur load flow equations diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi load flow equations pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus load flow equations dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada load flow equations, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data load flow equations yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang load flow equations dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada load flow equations dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait load flow equations") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam load flow equations", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil load flow equations sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada load flow equations rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada load flow equations. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam load flow equations</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan load flow equations secara tepat dalam rangkaian besaran dan hubungan kunci pada load flow equations. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil load flow equations dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam load flow equations dalam besaran dan hubungan kunci pada load flow equations</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah load flow equations, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — load flow equations — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada load flow equations. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks load flow equations.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada load flow equations, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada load flow equations yang memuat load flow equations: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada load flow equations baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada load flow equations diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada load flow equations, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada load flow equations. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan load flow equations") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan load flow equations" sebagai bekal masuk; tanpa bekal itu, load flow equations kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada load flow equations untuk dipakai pada bab berikutnya, "Pendalaman: newton-Raphson iteration". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendalaman: newton-Raphson iteration</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian newton-Raphson iteration dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung newton-Raphson iteration; Penerapan newton-Raphson iteration pada kasus nyata; Batas keabsahan dan kegagalan model newton-Raphson iteration. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: newton-Raphson iteration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian pendalaman: newton-Raphson iteration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai newton-Raphson iteration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian newton-Raphson iteration dalam pendalaman: newton-Raphson iteration</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (newton-Raphson iteration) diurai lebih dulu, sebab kekeliruan pada pendalaman: newton-Raphson iteration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: newton-Raphson iteration. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, newton-Raphson iteration meletakkan bekal bagi seluruh rangkaian pendalaman: newton-Raphson iteration. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pendalaman: newton-Raphson iteration dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian pendalaman: newton-Raphson iteration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai newton-Raphson iteration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: newton-Raphson iteration</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti newton-Raphson iteration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur newton-Raphson iteration diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi newton-Raphson iteration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus newton-Raphson iteration dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada newton-Raphson iteration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data newton-Raphson iteration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang newton-Raphson iteration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan newton-Raphson iteration pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan newton-Raphson iteration pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil newton-Raphson iteration sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan newton-Raphson iteration pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian pendalaman: newton-Raphson iteration. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil newton-Raphson iteration dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan newton-Raphson iteration pada kasus nyata dalam pendalaman: newton-Raphson iteration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung newton-Raphson iteration") dan subbab berikutnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada newton-Raphson iteration ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian pendalaman: newton-Raphson iteration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok newton-Raphson iteration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: newton-Raphson iteration</li>
    <li>Pokok kegagalan model newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti newton-Raphson iteration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur newton-Raphson iteration diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi newton-Raphson iteration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus newton-Raphson iteration dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada newton-Raphson iteration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data newton-Raphson iteration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang newton-Raphson iteration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: newton-Raphson iteration. Ruang subbab sebelumnya ("Penerapan newton-Raphson iteration pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan newton-Raphson iteration pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil newton-Raphson iteration sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian pendalaman: newton-Raphson iteration. Pada akhir subbab, pembaca sanggup membedakan newton-Raphson iteration dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: newton-Raphson iteration.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait newton-Raphson iteration dalam pendalaman: newton-Raphson iteration</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: newton-Raphson iteration. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pendalaman: newton-Raphson iteration dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian pendalaman: newton-Raphson iteration. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil newton-Raphson iteration dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan newton-Raphson iteration dalam pendalaman: newton-Raphson iteration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait newton-Raphson iteration") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pendalaman: newton-Raphson iteration dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada newton-Raphson iteration, kekeliruan khas pembaca adalah tertukar antara newton-Raphson iteration dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian pendalaman: newton-Raphson iteration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai newton-Raphson iteration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam newton-Raphson iteration dalam pendalaman: newton-Raphson iteration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: newton-Raphson iteration. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: newton-Raphson iteration untuk dipakai pada bab berikutnya, "Mekanisme di balik gauss-Seidel". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pendalaman: newton-Raphson iteration dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Mekanisme di balik gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar gauss-Seidel; Mekanisme gauss-Seidel langkah demi langkah; Bukti, data, dan contoh pendukung gauss-Seidel; Penerapan gauss-Seidel pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian mekanisme di balik gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik gauss-Seidel</li>
    <li>Pokok hubungan dasar gauss-Seidel pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik gauss-Seidel. Ruang subbab berikutnya ("Mekanisme gauss-Seidel langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gauss-Seidel meletakkan bekal bagi seluruh rangkaian mekanisme di balik gauss-Seidel. Ke depan, hasilnya diteruskan ke "Mekanisme gauss-Seidel langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik gauss-Seidel dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gauss-Seidel, kekeliruan khas pembaca adalah tertukar antara gauss-Seidel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme gauss-Seidel langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian mekanisme di balik gauss-Seidel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gauss-Seidel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gauss-Seidel langkah demi langkah dalam mekanisme di balik gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik gauss-Seidel. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gauss-Seidel") dan subbab berikutnya ("Bukti, data, dan contoh pendukung gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik gauss-Seidel dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gauss-Seidel, kekeliruan khas pembaca adalah tertukar antara gauss-Seidel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian mekanisme di balik gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik gauss-Seidel</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gauss-Seidel pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — gauss-Seidel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik gauss-Seidel. Ruang subbab sebelumnya ("Mekanisme gauss-Seidel langkah demi langkah") dan subbab berikutnya ("Penerapan gauss-Seidel pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme gauss-Seidel langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan gauss-Seidel pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan gauss-Seidel pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian mekanisme di balik gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gauss-Seidel pada kasus nyata dalam mekanisme di balik gauss-Seidel</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — gauss-Seidel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik gauss-Seidel. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gauss-Seidel") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik gauss-Seidel dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gauss-Seidel, kekeliruan khas pembaca adalah tertukar antara gauss-Seidel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian mekanisme di balik gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik gauss-Seidel</li>
    <li>Pokok kegagalan model gauss-Seidel pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik gauss-Seidel. Ruang subbab sebelumnya ("Penerapan gauss-Seidel pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan gauss-Seidel pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik gauss-Seidel dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian mekanisme di balik gauss-Seidel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gauss-Seidel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gauss-Seidel dalam mekanisme di balik gauss-Seidel</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik gauss-Seidel untuk dipakai pada bab berikutnya, "Studi kasus: convergence criteria pada sistem nyata". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gauss-Seidel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik gauss-Seidel. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: convergence criteria pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian convergence criteria dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar convergence criteria; Mekanisme convergence criteria langkah demi langkah; Batas keabsahan dan kegagalan model convergence criteria. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: convergence criteria pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian convergence criteria dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian studi kasus: convergence criteria pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok convergence criteria tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian convergence criteria dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: convergence criteria dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — convergence criteria — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: convergence criteria pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada convergence criteria bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal convergence criteria dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: convergence criteria pada sistem nyata diambil kasus yang memuat convergence criteria, lalu convergence criteria dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data convergence criteria dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga convergence criteria harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: convergence criteria pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, convergence criteria meletakkan bekal bagi seluruh rangkaian studi kasus: convergence criteria pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: convergence criteria pada sistem nyata dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian studi kasus: convergence criteria pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan convergence criteria dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: convergence criteria pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Pokok hubungan dasar convergence criteria pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti convergence criteria sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (convergence criteria) diurai lebih dulu, sebab kekeliruan pada studi kasus: convergence criteria pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur convergence criteria diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi convergence criteria pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus convergence criteria dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada convergence criteria, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data convergence criteria yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang convergence criteria dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: convergence criteria pada sistem nyata. Ruang subbab sebelumnya ("Pengertian convergence criteria dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme convergence criteria langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian convergence criteria dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme convergence criteria langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil convergence criteria sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada convergence criteria rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: convergence criteria pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme convergence criteria langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian studi kasus: convergence criteria pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan convergence criteria dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: convergence criteria pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme convergence criteria langkah demi langkah dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (convergence criteria) diurai lebih dulu, sebab kekeliruan pada studi kasus: convergence criteria pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: convergence criteria pada sistem nyata yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: convergence criteria pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar convergence criteria") dan subbab berikutnya ("Batas keabsahan dan kegagalan model convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada convergence criteria ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian studi kasus: convergence criteria pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan convergence criteria dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: convergence criteria pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Pokok kegagalan model convergence criteria pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — convergence criteria — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: convergence criteria pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: convergence criteria pada sistem nyata yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: convergence criteria pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme convergence criteria langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme convergence criteria langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian studi kasus: convergence criteria pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai convergence criteria — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai convergence criteria dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: convergence criteria dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — convergence criteria — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: convergence criteria pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada convergence criteria bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal convergence criteria dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: convergence criteria pada sistem nyata diambil kasus yang memuat convergence criteria, lalu convergence criteria dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data convergence criteria dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga convergence criteria harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: convergence criteria pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model convergence criteria") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: convergence criteria pada sistem nyata dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada convergence criteria, kekeliruan khas pembaca adalah tertukar antara convergence criteria dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian studi kasus: convergence criteria pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan convergence criteria dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: convergence criteria pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan convergence criteria dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — convergence criteria — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: convergence criteria pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: convergence criteria pada sistem nyata yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: convergence criteria pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai convergence criteria") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada convergence criteria ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian studi kasus: convergence criteria pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil convergence criteria dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam convergence criteria dalam studi kasus: convergence criteria pada sistem nyata</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: convergence criteria dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — convergence criteria — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: convergence criteria pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada convergence criteria bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal convergence criteria dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: convergence criteria pada sistem nyata diambil kasus yang memuat convergence criteria, lalu convergence criteria dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data convergence criteria dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga convergence criteria harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: convergence criteria pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: convergence criteria pada sistem nyata untuk dipakai pada bab berikutnya, "Jacobian matrix". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: convergence criteria pada sistem nyata dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Jacobian matrix</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian jacobian matrix dan kedudukannya dalam bab ini; Mekanisme jacobian matrix langkah demi langkah; Penerapan jacobian matrix pada kasus nyata; Batas keabsahan dan kegagalan model jacobian matrix. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan jacobian matrix sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian jacobian matrix dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian jacobian matrix. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jacobian matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian jacobian matrix dalam jacobian matrix</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jacobian matrix dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jacobian matrix bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jacobian matrix dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jacobian matrix diambil kasus yang memuat jacobian matrix, lalu jacobian matrix dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jacobian matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jacobian matrix harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jacobian matrix. Ruang subbab berikutnya ("Mekanisme jacobian matrix langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jacobian matrix meletakkan bekal bagi seluruh rangkaian jacobian matrix. Ke depan, hasilnya diteruskan ke "Mekanisme jacobian matrix langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan jacobian matrix dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme jacobian matrix langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian jacobian matrix. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jacobian matrix — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme jacobian matrix langkah demi langkah dalam jacobian matrix</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jacobian matrix dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jacobian matrix bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jacobian matrix dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jacobian matrix diambil kasus yang memuat jacobian matrix, lalu jacobian matrix dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jacobian matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jacobian matrix harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jacobian matrix. Ruang subbab sebelumnya ("Pengertian jacobian matrix dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan jacobian matrix pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian jacobian matrix dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan jacobian matrix pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan jacobian matrix dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jacobian matrix, kekeliruan khas pembaca adalah tertukar antara jacobian matrix dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan jacobian matrix pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian jacobian matrix. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jacobian matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan jacobian matrix pada kasus nyata dalam jacobian matrix</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jacobian matrix sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (jacobian matrix) diurai lebih dulu, sebab kekeliruan pada jacobian matrix umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jacobian matrix diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jacobian matrix pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jacobian matrix dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada jacobian matrix, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jacobian matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jacobian matrix dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jacobian matrix. Ruang subbab sebelumnya ("Mekanisme jacobian matrix langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme jacobian matrix langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jacobian matrix sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada jacobian matrix rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam jacobian matrix. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian jacobian matrix. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jacobian matrix dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam jacobian matrix</li>
    <li>Pokok kegagalan model jacobian matrix pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jacobian matrix sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (jacobian matrix) diurai lebih dulu, sebab kekeliruan pada jacobian matrix umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jacobian matrix diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jacobian matrix pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jacobian matrix dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada jacobian matrix, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jacobian matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jacobian matrix dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jacobian matrix. Ruang subbab sebelumnya ("Penerapan jacobian matrix pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan jacobian matrix pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jacobian matrix sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian jacobian matrix. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jacobian matrix dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jacobian matrix dalam jacobian matrix</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jacobian matrix dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — jacobian matrix — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di jacobian matrix, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jacobian matrix bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jacobian matrix dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jacobian matrix diambil kasus yang memuat jacobian matrix, lalu jacobian matrix dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jacobian matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jacobian matrix harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jacobian matrix. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model jacobian matrix") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan jacobian matrix dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian jacobian matrix. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jacobian matrix — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan jacobian matrix dalam jacobian matrix</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jacobian matrix dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — jacobian matrix — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam jacobian matrix. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jacobian matrix bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jacobian matrix dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi jacobian matrix diambil kasus yang memuat jacobian matrix, lalu jacobian matrix dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jacobian matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jacobian matrix harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam jacobian matrix. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang jacobian matrix") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam jacobian matrix", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan jacobian matrix dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jacobian matrix, kekeliruan khas pembaca adalah tertukar antara jacobian matrix dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam jacobian matrix</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jacobian matrix secara tepat dalam rangkaian jacobian matrix. Pada akhir subbab, pembaca sanggup membedakan jacobian matrix dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam jacobian matrix.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam jacobian matrix dalam jacobian matrix</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jacobian matrix sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — jacobian matrix — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam jacobian matrix. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jacobian matrix diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jacobian matrix pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jacobian matrix dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada jacobian matrix, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jacobian matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jacobian matrix dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam jacobian matrix. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan jacobian matrix") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan jacobian matrix" sebagai bekal masuk; tanpa bekal itu, jacobian matrix kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal jacobian matrix untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar gauss-Seidel". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jacobian matrix sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pertanyaan terbuka seputar gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme gauss-Seidel langkah demi langkah; Bukti, data, dan contoh pendukung gauss-Seidel; Pertanyaan terbuka terkait gauss-Seidel; Sejarah singkat pemahaman tentang gauss-Seidel. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme gauss-Seidel langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian pertanyaan terbuka seputar gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gauss-Seidel langkah demi langkah dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gauss-Seidel. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gauss-Seidel meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar gauss-Seidel. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar gauss-Seidel dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gauss-Seidel, kekeliruan khas pembaca adalah tertukar antara gauss-Seidel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian pertanyaan terbuka seputar gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gauss-Seidel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gauss-Seidel pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gauss-Seidel. Ruang subbab sebelumnya ("Mekanisme gauss-Seidel langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme gauss-Seidel langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian pertanyaan terbuka seputar gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gauss-Seidel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gauss-Seidel dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gauss-Seidel, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gauss-Seidel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gauss-Seidel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar gauss-Seidel yang memuat gauss-Seidel: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada gauss-Seidel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gauss-Seidel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gauss-Seidel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gauss-Seidel") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian pertanyaan terbuka seputar gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gauss-Seidel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gauss-Seidel dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar gauss-Seidel. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gauss-Seidel") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian pertanyaan terbuka seputar gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gauss-Seidel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gauss-Seidel dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — gauss-Seidel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar gauss-Seidel diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gauss-Seidel. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gauss-Seidel") dan subbab berikutnya ("Sintesis sementara mengenai gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar gauss-Seidel dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gauss-Seidel, kekeliruan khas pembaca adalah tertukar antara gauss-Seidel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian pertanyaan terbuka seputar gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gauss-Seidel dalam pertanyaan terbuka seputar gauss-Seidel</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gauss-Seidel, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gauss-Seidel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gauss-Seidel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar gauss-Seidel yang memuat gauss-Seidel: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada gauss-Seidel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gauss-Seidel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gauss-Seidel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar gauss-Seidel untuk dipakai pada bab berikutnya, "Keterkaitan gauss-Seidel dengan bahasan lain di buku ini". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan gauss-Seidel dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian gauss-Seidel dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung gauss-Seidel; Batas keabsahan dan kegagalan model gauss-Seidel; Pertanyaan terbuka terkait gauss-Seidel. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan gauss-Seidel dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gauss-Seidel dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gauss-Seidel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — gauss-Seidel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan gauss-Seidel dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gauss-Seidel meletakkan bekal bagi seluruh rangkaian keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gauss-Seidel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gauss-Seidel pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — gauss-Seidel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan gauss-Seidel dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian gauss-Seidel dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian gauss-Seidel dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan gauss-Seidel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model gauss-Seidel pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gauss-Seidel") dan subbab berikutnya ("Pertanyaan terbuka terkait gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gauss-Seidel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gauss-Seidel, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gauss-Seidel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gauss-Seidel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan gauss-Seidel dengan bahasan lain di buku ini yang memuat gauss-Seidel: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada gauss-Seidel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gauss-Seidel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gauss-Seidel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gauss-Seidel") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gauss-Seidel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gauss-Seidel, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — gauss-Seidel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gauss-Seidel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gauss-Seidel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan gauss-Seidel dengan bahasan lain di buku ini yang memuat gauss-Seidel: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada gauss-Seidel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gauss-Seidel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gauss-Seidel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gauss-Seidel") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gauss-Seidel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gauss-Seidel sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada keterkaitan gauss-Seidel dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gauss-Seidel diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gauss-Seidel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gauss-Seidel dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada gauss-Seidel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gauss-Seidel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gauss-Seidel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan gauss-Seidel dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gauss-Seidel") dan subbab berikutnya ("Sintesis sementara mengenai gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai gauss-Seidel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gauss-Seidel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gauss-Seidel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gauss-Seidel secara tepat dalam rangkaian keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan gauss-Seidel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gauss-Seidel dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gauss-Seidel dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (gauss-Seidel) diurai lebih dulu, sebab kekeliruan pada keterkaitan gauss-Seidel dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gauss-Seidel bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gauss-Seidel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan gauss-Seidel dengan bahasan lain di buku ini diambil kasus yang memuat gauss-Seidel, lalu gauss-Seidel dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gauss-Seidel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gauss-Seidel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gauss-Seidel dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gauss-Seidel") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan gauss-Seidel" sebagai bekal masuk; tanpa bekal itu, gauss-Seidel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan gauss-Seidel dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Newton-Raphson iteration". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan keterkaitan gauss-Seidel dengan bahasan lain di buku ini dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Newton-Raphson iteration</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian newton-Raphson iteration dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model newton-Raphson iteration; Pertanyaan terbuka terkait newton-Raphson iteration; Sejarah singkat pemahaman tentang newton-Raphson iteration. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan newton-Raphson iteration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian newton-Raphson iteration. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil newton-Raphson iteration dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (newton-Raphson iteration) diurai lebih dulu, sebab kekeliruan pada newton-Raphson iteration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam newton-Raphson iteration. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, newton-Raphson iteration meletakkan bekal bagi seluruh rangkaian newton-Raphson iteration. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian newton-Raphson iteration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai newton-Raphson iteration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam newton-Raphson iteration</li>
    <li>Pokok kegagalan model newton-Raphson iteration pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam newton-Raphson iteration. Ruang subbab sebelumnya ("Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian newton-Raphson iteration dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan newton-Raphson iteration dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian newton-Raphson iteration. Pada akhir subbab, pembaca sanggup membedakan newton-Raphson iteration dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam newton-Raphson iteration.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: newton-Raphson iteration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada newton-Raphson iteration bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal newton-Raphson iteration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi newton-Raphson iteration diambil kasus yang memuat newton-Raphson iteration, lalu newton-Raphson iteration dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data newton-Raphson iteration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga newton-Raphson iteration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam newton-Raphson iteration. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model newton-Raphson iteration") dan subbab berikutnya ("Sejarah singkat pemahaman tentang newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan newton-Raphson iteration dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian newton-Raphson iteration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok newton-Raphson iteration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah newton-Raphson iteration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks newton-Raphson iteration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada newton-Raphson iteration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang newton-Raphson iteration yang memuat newton-Raphson iteration: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada newton-Raphson iteration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada newton-Raphson iteration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada newton-Raphson iteration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait newton-Raphson iteration") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian newton-Raphson iteration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok newton-Raphson iteration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti newton-Raphson iteration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — newton-Raphson iteration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di newton-Raphson iteration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur newton-Raphson iteration diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi newton-Raphson iteration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus newton-Raphson iteration dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada newton-Raphson iteration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data newton-Raphson iteration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang newton-Raphson iteration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam newton-Raphson iteration. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang newton-Raphson iteration") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam newton-Raphson iteration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil newton-Raphson iteration sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada newton-Raphson iteration rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam newton-Raphson iteration. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam newton-Raphson iteration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan newton-Raphson iteration secara tepat dalam rangkaian newton-Raphson iteration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai newton-Raphson iteration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam newton-Raphson iteration dalam newton-Raphson iteration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti newton-Raphson iteration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — newton-Raphson iteration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam newton-Raphson iteration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur newton-Raphson iteration diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi newton-Raphson iteration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus newton-Raphson iteration dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada newton-Raphson iteration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data newton-Raphson iteration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang newton-Raphson iteration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini newton-Raphson iteration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan newton-Raphson iteration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan newton-Raphson iteration" sebagai bekal masuk; tanpa bekal itu, newton-Raphson iteration kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal newton-Raphson iteration untuk dipakai pada bab berikutnya, "Convergence criteria". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil newton-Raphson iteration sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Convergence criteria</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian convergence criteria dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung convergence criteria; Penerapan convergence criteria pada kasus nyata; Salah tafsir yang lazim mengenai convergence criteria. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan convergence criteria sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian convergence criteria dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian convergence criteria. Pada akhir subbab, pembaca sanggup membedakan convergence criteria dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam convergence criteria.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian convergence criteria dalam convergence criteria</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: convergence criteria dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (convergence criteria) diurai lebih dulu, sebab kekeliruan pada convergence criteria umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada convergence criteria bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal convergence criteria dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi convergence criteria diambil kasus yang memuat convergence criteria, lalu convergence criteria dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data convergence criteria dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga convergence criteria harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, convergence criteria meletakkan bekal bagi seluruh rangkaian convergence criteria. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan convergence criteria dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian convergence criteria. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil convergence criteria dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam convergence criteria</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung convergence criteria pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti convergence criteria sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — convergence criteria — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam convergence criteria. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur convergence criteria diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi convergence criteria pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus convergence criteria dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada convergence criteria, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data convergence criteria yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang convergence criteria dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian convergence criteria dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan convergence criteria pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian convergence criteria dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan convergence criteria pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil convergence criteria sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan convergence criteria pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian convergence criteria. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil convergence criteria dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan convergence criteria pada kasus nyata dalam convergence criteria</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — convergence criteria — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di convergence criteria, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang convergence criteria yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung convergence criteria") dan subbab berikutnya ("Salah tafsir yang lazim mengenai convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada convergence criteria ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian convergence criteria. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai convergence criteria — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai convergence criteria dalam convergence criteria</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — convergence criteria — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam convergence criteria. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang convergence criteria yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan convergence criteria pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan convergence criteria pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada convergence criteria ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian convergence criteria. Pada akhir subbab, pembaca sanggup membedakan convergence criteria dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam convergence criteria.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait convergence criteria dalam convergence criteria</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti convergence criteria sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — convergence criteria — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di convergence criteria, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur convergence criteria diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi convergence criteria pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus convergence criteria dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada convergence criteria, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data convergence criteria yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang convergence criteria dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai convergence criteria") dan subbab berikutnya ("Sejarah singkat pemahaman tentang convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil convergence criteria sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian convergence criteria. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok convergence criteria tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang convergence criteria dalam convergence criteria</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (convergence criteria) diurai lebih dulu, sebab kekeliruan pada convergence criteria umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang convergence criteria yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam convergence criteria. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait convergence criteria") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam convergence criteria", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam convergence criteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan convergence criteria secara tepat dalam rangkaian convergence criteria. Pada akhir subbab, pembaca sanggup membedakan convergence criteria dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam convergence criteria.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam convergence criteria dalam convergence criteria</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah convergence criteria, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (convergence criteria) diurai lebih dulu, sebab kekeliruan pada convergence criteria umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks convergence criteria.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada convergence criteria, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang convergence criteria yang memuat convergence criteria: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada convergence criteria baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada convergence criteria diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada convergence criteria, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini convergence criteria dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang convergence criteria") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang convergence criteria" sebagai bekal masuk; tanpa bekal itu, convergence criteria kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal convergence criteria untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami PQ/PV/Slack bus". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Perbandingan pendekatan dalam memahami PQ/PV/Slack bus</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui bukti, data, dan contoh pendukung PQ/PV/Slack bus; Penerapan PQ/PV/Slack bus pada kasus nyata; Batas keabsahan dan kegagalan model PQ/PV/Slack bus; Pertanyaan terbuka terkait PQ/PV/Slack bus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami PQ/PV/Slack bus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PQ/PV/Slack bus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PQ/PV/Slack bus dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — PQ/PV/Slack bus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PQ/PV/Slack bus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PQ/PV/Slack bus bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PQ/PV/Slack bus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami PQ/PV/Slack bus diambil kasus yang memuat PQ/PV/Slack bus, lalu PQ/PV/Slack bus dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PQ/PV/Slack bus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PQ/PV/Slack bus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ruang subbab berikutnya ("Penerapan PQ/PV/Slack bus pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PQ/PV/Slack bus meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ke depan, hasilnya diteruskan ke "Penerapan PQ/PV/Slack bus pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami PQ/PV/Slack bus dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan PQ/PV/Slack bus pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PQ/PV/Slack bus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PQ/PV/Slack bus pada kasus nyata dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PQ/PV/Slack bus, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (PQ/PV/Slack bus) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PQ/PV/Slack bus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PQ/PV/Slack bus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PQ/PV/Slack bus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PQ/PV/Slack bus yang memuat PQ/PV/Slack bus: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada PQ/PV/Slack bus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PQ/PV/Slack bus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PQ/PV/Slack bus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PQ/PV/Slack bus") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PQ/PV/Slack bus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PQ/PV/Slack bus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Pokok kegagalan model PQ/PV/Slack bus pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PQ/PV/Slack bus sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PQ/PV/Slack bus diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PQ/PV/Slack bus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PQ/PV/Slack bus dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada PQ/PV/Slack bus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PQ/PV/Slack bus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PQ/PV/Slack bus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PQ/PV/Slack bus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan PQ/PV/Slack bus pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PQ/PV/Slack bus pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PQ/PV/Slack bus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PQ/PV/Slack bus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PQ/PV/Slack bus dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PQ/PV/Slack bus, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (PQ/PV/Slack bus) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PQ/PV/Slack bus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PQ/PV/Slack bus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PQ/PV/Slack bus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PQ/PV/Slack bus yang memuat PQ/PV/Slack bus: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada PQ/PV/Slack bus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PQ/PV/Slack bus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PQ/PV/Slack bus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PQ/PV/Slack bus") dan subbab berikutnya ("Sintesis sementara mengenai PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PQ/PV/Slack bus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai PQ/PV/Slack bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PQ/PV/Slack bus secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PQ/PV/Slack bus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PQ/PV/Slack bus dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PQ/PV/Slack bus, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — PQ/PV/Slack bus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PQ/PV/Slack bus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PQ/PV/Slack bus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PQ/PV/Slack bus yang memuat PQ/PV/Slack bus: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada PQ/PV/Slack bus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PQ/PV/Slack bus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PQ/PV/Slack bus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PQ/PV/Slack bus. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PQ/PV/Slack bus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PQ/PV/Slack bus" sebagai bekal masuk; tanpa bekal itu, PQ/PV/Slack bus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami PQ/PV/Slack bus untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: analisis Aliran Daya: Newton-Raphson dan Gauss-Seidel. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Analisis Sistem Tenaga. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
