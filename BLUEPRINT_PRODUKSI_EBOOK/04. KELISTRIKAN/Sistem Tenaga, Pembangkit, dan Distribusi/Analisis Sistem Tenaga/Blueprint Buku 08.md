<h1>Harmonic Analysis dan Filter Design</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Harmonic load flow; harmonic penetration; active/passive filter design; resonance detection; IEEE 519 compliance. TIDAK membahas harmonisa measurement (di rumpun Kualitas Daya dan Harmonisa (Sistem Tenaga, Pembangkit, dan Distribusi))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: harmonic Analysis dan Filter Design</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: harmonic Analysis dan Filter Design sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: harmonic Analysis dan Filter Design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: harmonic Analysis dan Filter Design yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: harmonic Analysis dan Filter Design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: harmonic Analysis dan Filter Design yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: harmonic Analysis dan Filter Design umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: harmonic Analysis dan Filter Design yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: harmonic Analysis dan Filter Design diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: harmonic Analysis dan Filter Design dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: harmonic Analysis dan Filter Design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: harmonic Analysis dan Filter Design diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: harmonic Analysis dan Filter Design. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: harmonic Analysis dan Filter Design untuk dipakai pada bab berikutnya, "Pendalaman: harmonic load flow". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: harmonic Analysis dan Filter Design dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pendalaman: harmonic load flow</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui bukti, data, dan contoh pendukung harmonic load flow; Penerapan harmonic load flow pada kasus nyata; Batas keabsahan dan kegagalan model harmonic load flow; Salah tafsir yang lazim mengenai harmonic load flow. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: harmonic load flow sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian pendalaman: harmonic load flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: harmonic load flow</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung harmonic load flow pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada pendalaman: harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: harmonic load flow. Ruang subbab berikutnya ("Penerapan harmonic load flow pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic load flow meletakkan bekal bagi seluruh rangkaian pendalaman: harmonic load flow. Ke depan, hasilnya diteruskan ke "Penerapan harmonic load flow pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan harmonic load flow pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian pendalaman: harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic load flow pada kasus nyata dalam pendalaman: harmonic load flow</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: harmonic load flow. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung harmonic load flow") dan subbab berikutnya ("Batas keabsahan dan kegagalan model harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada harmonic load flow ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian pendalaman: harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: harmonic load flow</li>
    <li>Pokok kegagalan model harmonic load flow pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada pendalaman: harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: harmonic load flow. Ruang subbab sebelumnya ("Penerapan harmonic load flow pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic load flow pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian pendalaman: harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai harmonic load flow dalam pendalaman: harmonic load flow</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: harmonic load flow. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model harmonic load flow") dan subbab berikutnya ("Sejarah singkat pemahaman tentang harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada harmonic load flow ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian pendalaman: harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang harmonic load flow dalam pendalaman: harmonic load flow</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada pendalaman: harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: harmonic load flow. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai harmonic load flow") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian pendalaman: harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan harmonic load flow dalam pendalaman: harmonic load flow</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: harmonic load flow. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang harmonic load flow") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic load flow rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: harmonic load flow. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian pendalaman: harmonic load flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam harmonic load flow dalam pendalaman: harmonic load flow</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — harmonic load flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: harmonic load flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: harmonic load flow. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: harmonic load flow untuk dipakai pada bab berikutnya, "Model teoretis untuk harmonic penetration". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Model teoretis untuk harmonic penetration</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme harmonic penetration langkah demi langkah; Bukti, data, dan contoh pendukung harmonic penetration; Pertanyaan terbuka terkait harmonic penetration; Sejarah singkat pemahaman tentang harmonic penetration. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk harmonic penetration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme harmonic penetration langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian model teoretis untuk harmonic penetration. Pada akhir subbab, pembaca sanggup membedakan harmonic penetration dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk harmonic penetration.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme harmonic penetration langkah demi langkah dalam model teoretis untuk harmonic penetration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic penetration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — harmonic penetration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk harmonic penetration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic penetration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic penetration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk harmonic penetration yang memuat harmonic penetration: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada harmonic penetration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic penetration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic penetration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk harmonic penetration dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic penetration meletakkan bekal bagi seluruh rangkaian model teoretis untuk harmonic penetration. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada harmonic penetration ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian model teoretis untuk harmonic penetration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic penetration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk harmonic penetration</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung harmonic penetration pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic penetration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — harmonic penetration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk harmonic penetration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic penetration diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic penetration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic penetration dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada harmonic penetration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic penetration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic penetration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk harmonic penetration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme harmonic penetration langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme harmonic penetration langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic penetration sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian model teoretis untuk harmonic penetration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic penetration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait harmonic penetration dalam model teoretis untuk harmonic penetration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic penetration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (harmonic penetration) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk harmonic penetration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic penetration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic penetration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk harmonic penetration yang memuat harmonic penetration: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada harmonic penetration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic penetration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic penetration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk harmonic penetration. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung harmonic penetration") dan subbab berikutnya ("Sejarah singkat pemahaman tentang harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung harmonic penetration" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian model teoretis untuk harmonic penetration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic penetration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang harmonic penetration dalam model teoretis untuk harmonic penetration</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic penetration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (harmonic penetration) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk harmonic penetration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic penetration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic penetration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk harmonic penetration yang memuat harmonic penetration: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada harmonic penetration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic penetration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic penetration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk harmonic penetration. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait harmonic penetration") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait harmonic penetration" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian model teoretis untuk harmonic penetration. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic penetration dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan harmonic penetration dalam model teoretis untuk harmonic penetration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic penetration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — harmonic penetration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk harmonic penetration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic penetration diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic penetration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic penetration dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada harmonic penetration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic penetration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic penetration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk harmonic penetration. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang harmonic penetration") dan subbab berikutnya ("Sintesis sementara mengenai harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang harmonic penetration" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic penetration sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic penetration rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk harmonic penetration. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian model teoretis untuk harmonic penetration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic penetration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai harmonic penetration dalam model teoretis untuk harmonic penetration</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic penetration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — harmonic penetration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk harmonic penetration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic penetration diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic penetration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic penetration dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada harmonic penetration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic penetration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic penetration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk harmonic penetration. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan harmonic penetration" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk harmonic penetration untuk dipakai pada bab berikutnya, "Studi kasus: active/passive filter design pada sistem nyata". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic penetration sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Studi kasus: active/passive filter design pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian active/passive filter design dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar active/passive filter design; Mekanisme active/passive filter design langkah demi langkah; Pertanyaan terbuka terkait active/passive filter design. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: active/passive filter design pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian active/passive filter design dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian studi kasus: active/passive filter design pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai active/passive filter design — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian active/passive filter design dalam studi kasus: active/passive filter design pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (active/passive filter design) diurai lebih dulu, sebab kekeliruan pada studi kasus: active/passive filter design pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: active/passive filter design pada sistem nyata yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: active/passive filter design pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, active/passive filter design meletakkan bekal bagi seluruh rangkaian studi kasus: active/passive filter design pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian studi kasus: active/passive filter design pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: active/passive filter design pada sistem nyata</li>
    <li>Pokok hubungan dasar active/passive filter design pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: active/passive filter design pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: active/passive filter design pada sistem nyata diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: active/passive filter design pada sistem nyata. Ruang subbab sebelumnya ("Pengertian active/passive filter design dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme active/passive filter design langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian active/passive filter design dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme active/passive filter design langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: active/passive filter design pada sistem nyata dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada active/passive filter design, kekeliruan khas pembaca adalah tertukar antara active/passive filter design dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme active/passive filter design langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian studi kasus: active/passive filter design pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme active/passive filter design langkah demi langkah dalam studi kasus: active/passive filter design pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (active/passive filter design) diurai lebih dulu, sebab kekeliruan pada studi kasus: active/passive filter design pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: active/passive filter design pada sistem nyata yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: active/passive filter design pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar active/passive filter design") dan subbab berikutnya ("Pertanyaan terbuka terkait active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian studi kasus: active/passive filter design pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait active/passive filter design dalam studi kasus: active/passive filter design pada sistem nyata</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: active/passive filter design pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: active/passive filter design pada sistem nyata yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: active/passive filter design pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme active/passive filter design langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme active/passive filter design langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian studi kasus: active/passive filter design pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang active/passive filter design dalam studi kasus: active/passive filter design pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: active/passive filter design pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: active/passive filter design pada sistem nyata diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: active/passive filter design pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait active/passive filter design") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: active/passive filter design pada sistem nyata dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian studi kasus: active/passive filter design pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan active/passive filter design dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: active/passive filter design pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan active/passive filter design dalam studi kasus: active/passive filter design pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (active/passive filter design) diurai lebih dulu, sebab kekeliruan pada studi kasus: active/passive filter design pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: active/passive filter design pada sistem nyata yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: active/passive filter design pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: active/passive filter design pada sistem nyata untuk dipakai pada bab berikutnya, "Resonance detection". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bus slack, bus PV, dan bus PQ dalam studi aliran daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Resonance detection</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme resonance detection langkah demi langkah; Penerapan resonance detection pada kasus nyata; Batas keabsahan dan kegagalan model resonance detection; Salah tafsir yang lazim mengenai resonance detection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan resonance detection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme resonance detection langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme resonance detection langkah demi langkah dalam resonance detection</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resonance detection dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan resonance detection pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resonance detection meletakkan bekal bagi seluruh rangkaian resonance detection. Ke depan, hasilnya diteruskan ke "Penerapan resonance detection pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan resonance detection dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonance detection, kekeliruan khas pembaca adalah tertukar antara resonance detection dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan resonance detection pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian resonance detection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonance detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan resonance detection pada kasus nyata dalam resonance detection</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resonance detection. Ruang subbab sebelumnya ("Mekanisme resonance detection langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme resonance detection langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan resonance detection dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonance detection, kekeliruan khas pembaca adalah tertukar antara resonance detection dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam resonance detection</li>
    <li>Pokok kegagalan model resonance detection pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (resonance detection) diurai lebih dulu, sebab kekeliruan pada resonance detection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resonance detection. Ruang subbab sebelumnya ("Penerapan resonance detection pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan resonance detection pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian resonance detection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonance detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai resonance detection dalam resonance detection</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (resonance detection) diurai lebih dulu, sebab kekeliruan pada resonance detection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resonance detection. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resonance detection") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada resonance detection ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian resonance detection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonance detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan resonance detection dalam resonance detection</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resonance detection. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai resonance detection") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan resonance detection dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonance detection, kekeliruan khas pembaca adalah tertukar antara resonance detection dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resonance detection dalam resonance detection</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resonance detection. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal resonance detection untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan harmonic load flow". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan resonance detection dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan harmonic load flow</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme harmonic load flow langkah demi langkah; Bukti, data, dan contoh pendukung harmonic load flow; Penerapan harmonic load flow pada kasus nyata; Salah tafsir yang lazim mengenai harmonic load flow. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan harmonic load flow sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme harmonic load flow langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian contoh penerapan gagasan harmonic load flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme harmonic load flow langkah demi langkah dalam contoh penerapan gagasan harmonic load flow</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan harmonic load flow diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic load flow meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan harmonic load flow. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan harmonic load flow dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada harmonic load flow, kekeliruan khas pembaca adalah tertukar antara harmonic load flow dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian contoh penerapan gagasan harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan harmonic load flow</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung harmonic load flow pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme harmonic load flow langkah demi langkah") dan subbab berikutnya ("Penerapan harmonic load flow pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme harmonic load flow langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan harmonic load flow pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan harmonic load flow pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian contoh penerapan gagasan harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic load flow pada kasus nyata dalam contoh penerapan gagasan harmonic load flow</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan harmonic load flow diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan harmonic load flow. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung harmonic load flow") dan subbab berikutnya ("Salah tafsir yang lazim mengenai harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan harmonic load flow dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada harmonic load flow, kekeliruan khas pembaca adalah tertukar antara harmonic load flow dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian contoh penerapan gagasan harmonic load flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai harmonic load flow dalam contoh penerapan gagasan harmonic load flow</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan harmonic load flow. Ruang subbab sebelumnya ("Penerapan harmonic load flow pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic load flow pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic load flow rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan harmonic load flow. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Gauss-Seidel sederhana tetapi lambat konvergen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian contoh penerapan gagasan harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait harmonic load flow dalam contoh penerapan gagasan harmonic load flow</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai harmonic load flow") dan subbab berikutnya ("Sejarah singkat pemahaman tentang harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian contoh penerapan gagasan harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang harmonic load flow dalam contoh penerapan gagasan harmonic load flow</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan harmonic load flow diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan harmonic load flow untuk dipakai pada bab berikutnya, "Harmonic load flow". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan harmonic load flow dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Harmonic load flow</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme harmonic load flow langkah demi langkah; Penerapan harmonic load flow pada kasus nyata; Batas keabsahan dan kegagalan model harmonic load flow; Pertanyaan terbuka terkait harmonic load flow. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan harmonic load flow sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme harmonic load flow langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian harmonic load flow. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic load flow — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme harmonic load flow langkah demi langkah dalam harmonic load flow</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — harmonic load flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di harmonic load flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam harmonic load flow. Ruang subbab berikutnya ("Penerapan harmonic load flow pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic load flow meletakkan bekal bagi seluruh rangkaian harmonic load flow. Ke depan, hasilnya diteruskan ke "Penerapan harmonic load flow pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada harmonic load flow ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan harmonic load flow pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic load flow pada kasus nyata dalam harmonic load flow</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi harmonic load flow diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam harmonic load flow. Ruang subbab sebelumnya ("Mekanisme harmonic load flow langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme harmonic load flow langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan harmonic load flow dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada harmonic load flow, kekeliruan khas pembaca adalah tertukar antara harmonic load flow dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam harmonic load flow</li>
    <li>Pokok kegagalan model harmonic load flow pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — harmonic load flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di harmonic load flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam harmonic load flow. Ruang subbab sebelumnya ("Penerapan harmonic load flow pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic load flow pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian harmonic load flow. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic load flow — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait harmonic load flow dalam harmonic load flow</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam harmonic load flow. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model harmonic load flow") dan subbab berikutnya ("Sejarah singkat pemahaman tentang harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang harmonic load flow dalam harmonic load flow</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi harmonic load flow diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam harmonic load flow. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait harmonic load flow") dan subbab berikutnya ("Sintesis sementara mengenai harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan harmonic load flow dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian harmonic load flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai harmonic load flow dalam harmonic load flow</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — harmonic load flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di harmonic load flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem matriks admitansi bus Ybus merangkum topologi jaringan pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal harmonic load flow untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar IEEE 519 compliance". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pertanyaan terbuka seputar IEEE 519 compliance</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian IEEE 519 compliance dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung IEEE 519 compliance; Penerapan IEEE 519 compliance pada kasus nyata; Teknik pengukuran yang terkait dengan IEEE 519 compliance. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar IEEE 519 compliance sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IEEE 519 compliance dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian pertanyaan terbuka seputar IEEE 519 compliance. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 519 compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IEEE 519 compliance dalam pertanyaan terbuka seputar IEEE 519 compliance</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 519 compliance dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — IEEE 519 compliance — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar IEEE 519 compliance, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 519 compliance bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 519 compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IEEE 519 compliance diambil kasus yang memuat IEEE 519 compliance, lalu IEEE 519 compliance dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 519 compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 519 compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar IEEE 519 compliance. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IEEE 519 compliance meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar IEEE 519 compliance. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung IEEE 519 compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IEEE 519 compliance dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian pertanyaan terbuka seputar IEEE 519 compliance. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 519 compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar IEEE 519 compliance</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung IEEE 519 compliance pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IEEE 519 compliance sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — IEEE 519 compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IEEE 519 compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IEEE 519 compliance diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IEEE 519 compliance pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IEEE 519 compliance dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada IEEE 519 compliance, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IEEE 519 compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IEEE 519 compliance dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar IEEE 519 compliance. Ruang subbab sebelumnya ("Pengertian IEEE 519 compliance dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan IEEE 519 compliance pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian IEEE 519 compliance dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan IEEE 519 compliance pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IEEE 519 compliance sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan IEEE 519 compliance pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian pertanyaan terbuka seputar IEEE 519 compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IEEE 519 compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IEEE 519 compliance pada kasus nyata dalam pertanyaan terbuka seputar IEEE 519 compliance</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 519 compliance dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — IEEE 519 compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IEEE 519 compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 519 compliance bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 519 compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IEEE 519 compliance diambil kasus yang memuat IEEE 519 compliance, lalu IEEE 519 compliance dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 519 compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 519 compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar IEEE 519 compliance. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung IEEE 519 compliance") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung IEEE 519 compliance" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan IEEE 519 compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IEEE 519 compliance dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IEEE 519 compliance, kekeliruan khas pembaca adalah tertukar antara IEEE 519 compliance dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian pertanyaan terbuka seputar IEEE 519 compliance. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 519 compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IEEE 519 compliance dalam pertanyaan terbuka seputar IEEE 519 compliance</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 519 compliance dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — IEEE 519 compliance — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar IEEE 519 compliance, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 519 compliance bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 519 compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IEEE 519 compliance diambil kasus yang memuat IEEE 519 compliance, lalu IEEE 519 compliance dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 519 compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 519 compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar IEEE 519 compliance. Ruang subbab sebelumnya ("Penerapan IEEE 519 compliance pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan IEEE 519 compliance pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam IEEE 519 compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IEEE 519 compliance dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IEEE 519 compliance, kekeliruan khas pembaca adalah tertukar antara IEEE 519 compliance dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian pertanyaan terbuka seputar IEEE 519 compliance. Pada akhir subbab, pembaca sanggup membedakan IEEE 519 compliance dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar IEEE 519 compliance.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam IEEE 519 compliance dalam pertanyaan terbuka seputar IEEE 519 compliance</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 519 compliance dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — IEEE 519 compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IEEE 519 compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 519 compliance bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 519 compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IEEE 519 compliance diambil kasus yang memuat IEEE 519 compliance, lalu IEEE 519 compliance dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 519 compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 519 compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar IEEE 519 compliance dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan IEEE 519 compliance" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar IEEE 519 compliance untuk dipakai pada bab berikutnya, "Mekanisme di balik harmonic load flow". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IEEE 519 compliance dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Mekanisme di balik harmonic load flow</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian harmonic load flow dan kedudukannya dalam bab ini; Mekanisme harmonic load flow langkah demi langkah; Bukti, data, dan contoh pendukung harmonic load flow; Penerapan harmonic load flow pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik harmonic load flow sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian harmonic load flow dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian mekanisme di balik harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian harmonic load flow dalam mekanisme di balik harmonic load flow</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik harmonic load flow diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik harmonic load flow. Ruang subbab berikutnya ("Mekanisme harmonic load flow langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic load flow meletakkan bekal bagi seluruh rangkaian mekanisme di balik harmonic load flow. Ke depan, hasilnya diteruskan ke "Mekanisme harmonic load flow langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan mekanisme di balik harmonic load flow dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme harmonic load flow langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian mekanisme di balik harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme harmonic load flow langkah demi langkah dalam mekanisme di balik harmonic load flow</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik harmonic load flow. Ruang subbab sebelumnya ("Pengertian harmonic load flow dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian harmonic load flow dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada harmonic load flow ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian mekanisme di balik harmonic load flow. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic load flow — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik harmonic load flow</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung harmonic load flow pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme harmonic load flow langkah demi langkah") dan subbab berikutnya ("Penerapan harmonic load flow pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme harmonic load flow langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan harmonic load flow pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan harmonic load flow pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian mekanisme di balik harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic load flow pada kasus nyata dalam mekanisme di balik harmonic load flow</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik harmonic load flow. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung harmonic load flow") dan subbab berikutnya ("Batas keabsahan dan kegagalan model harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada harmonic load flow ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian mekanisme di balik harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik harmonic load flow</li>
    <li>Pokok kegagalan model harmonic load flow pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — harmonic load flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik harmonic load flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik harmonic load flow. Ruang subbab sebelumnya ("Penerapan harmonic load flow pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic load flow pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian mekanisme di balik harmonic load flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan harmonic load flow dalam mekanisme di balik harmonic load flow</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model harmonic load flow") dan subbab berikutnya ("Sintesis sementara mengenai harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic load flow rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik harmonic load flow. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian mekanisme di balik harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai harmonic load flow dalam mekanisme di balik harmonic load flow</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik harmonic load flow untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan active/passive filter design". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh penerapan gagasan active/passive filter design</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme active/passive filter design langkah demi langkah; Penerapan active/passive filter design pada kasus nyata; Batas keabsahan dan kegagalan model active/passive filter design; Pertanyaan terbuka terkait active/passive filter design. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan active/passive filter design sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme active/passive filter design langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian contoh penerapan gagasan active/passive filter design. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme active/passive filter design langkah demi langkah dalam contoh penerapan gagasan active/passive filter design</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (active/passive filter design) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan active/passive filter design umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan active/passive filter design. Ruang subbab berikutnya ("Penerapan active/passive filter design pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, active/passive filter design meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan active/passive filter design. Ke depan, hasilnya diteruskan ke "Penerapan active/passive filter design pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan active/passive filter design pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian contoh penerapan gagasan active/passive filter design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan active/passive filter design pada kasus nyata dalam contoh penerapan gagasan active/passive filter design</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan active/passive filter design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme active/passive filter design langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme active/passive filter design langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian contoh penerapan gagasan active/passive filter design. Pada akhir subbab, pembaca sanggup membedakan active/passive filter design dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan active/passive filter design.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan active/passive filter design</li>
    <li>Pokok kegagalan model active/passive filter design pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti active/passive filter design sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (active/passive filter design) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan active/passive filter design umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur active/passive filter design diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi active/passive filter design pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus active/passive filter design dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada active/passive filter design, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data active/passive filter design yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang active/passive filter design dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan active/passive filter design. Ruang subbab sebelumnya ("Penerapan active/passive filter design pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan active/passive filter design pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil active/passive filter design sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian contoh penerapan gagasan active/passive filter design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait active/passive filter design dalam contoh penerapan gagasan active/passive filter design</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (active/passive filter design) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan active/passive filter design umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan active/passive filter design diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan active/passive filter design. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model active/passive filter design") dan subbab berikutnya ("Sintesis sementara mengenai active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan active/passive filter design dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian contoh penerapan gagasan active/passive filter design. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai active/passive filter design dalam contoh penerapan gagasan active/passive filter design</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan active/passive filter design diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan active/passive filter design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan active/passive filter design untuk dipakai pada bab berikutnya, "Model teoretis untuk IEEE 519 compliance". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan active/passive filter design dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk IEEE 519 compliance</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar IEEE 519 compliance; Mekanisme IEEE 519 compliance langkah demi langkah; Bukti, data, dan contoh pendukung IEEE 519 compliance; Batas keabsahan dan kegagalan model IEEE 519 compliance. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk IEEE 519 compliance sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian model teoretis untuk IEEE 519 compliance. Pada akhir subbab, pembaca sanggup membedakan IEEE 519 compliance dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk IEEE 519 compliance.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk IEEE 519 compliance</li>
    <li>Pokok hubungan dasar IEEE 519 compliance pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 519 compliance dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (IEEE 519 compliance) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk IEEE 519 compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 519 compliance bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 519 compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk IEEE 519 compliance diambil kasus yang memuat IEEE 519 compliance, lalu IEEE 519 compliance dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 519 compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 519 compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk IEEE 519 compliance. Ruang subbab berikutnya ("Mekanisme IEEE 519 compliance langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IEEE 519 compliance meletakkan bekal bagi seluruh rangkaian model teoretis untuk IEEE 519 compliance. Ke depan, hasilnya diteruskan ke "Mekanisme IEEE 519 compliance langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk IEEE 519 compliance dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IEEE 519 compliance, kekeliruan khas pembaca adalah tertukar antara IEEE 519 compliance dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme IEEE 519 compliance langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian model teoretis untuk IEEE 519 compliance. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 519 compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme IEEE 519 compliance langkah demi langkah dalam model teoretis untuk IEEE 519 compliance</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IEEE 519 compliance sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (IEEE 519 compliance) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk IEEE 519 compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IEEE 519 compliance diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IEEE 519 compliance pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IEEE 519 compliance dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada IEEE 519 compliance, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IEEE 519 compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IEEE 519 compliance dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk IEEE 519 compliance. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IEEE 519 compliance") dan subbab berikutnya ("Bukti, data, dan contoh pendukung IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar IEEE 519 compliance" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung IEEE 519 compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IEEE 519 compliance sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada IEEE 519 compliance rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk IEEE 519 compliance. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian model teoretis untuk IEEE 519 compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IEEE 519 compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk IEEE 519 compliance</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung IEEE 519 compliance pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 519 compliance, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — IEEE 519 compliance — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk IEEE 519 compliance, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 519 compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 519 compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk IEEE 519 compliance yang memuat IEEE 519 compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada IEEE 519 compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 519 compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 519 compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk IEEE 519 compliance dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme IEEE 519 compliance langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme IEEE 519 compliance langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model IEEE 519 compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian model teoretis untuk IEEE 519 compliance. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 519 compliance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk IEEE 519 compliance</li>
    <li>Pokok kegagalan model IEEE 519 compliance pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 519 compliance dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (IEEE 519 compliance) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk IEEE 519 compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 519 compliance bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 519 compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk IEEE 519 compliance diambil kasus yang memuat IEEE 519 compliance, lalu IEEE 519 compliance dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 519 compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 519 compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk IEEE 519 compliance. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung IEEE 519 compliance") dan subbab berikutnya ("Pertanyaan terbuka terkait IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung IEEE 519 compliance" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait IEEE 519 compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk IEEE 519 compliance dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian model teoretis untuk IEEE 519 compliance. Pada akhir subbab, pembaca sanggup membedakan IEEE 519 compliance dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk IEEE 519 compliance.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IEEE 519 compliance dalam model teoretis untuk IEEE 519 compliance</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 519 compliance, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — IEEE 519 compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk IEEE 519 compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 519 compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 519 compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk IEEE 519 compliance yang memuat IEEE 519 compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada IEEE 519 compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 519 compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 519 compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk IEEE 519 compliance. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IEEE 519 compliance") dan subbab berikutnya ("Sejarah singkat pemahaman tentang IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model IEEE 519 compliance" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang IEEE 519 compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian model teoretis untuk IEEE 519 compliance. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IEEE 519 compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang IEEE 519 compliance dalam model teoretis untuk IEEE 519 compliance</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IEEE 519 compliance dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — IEEE 519 compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk IEEE 519 compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IEEE 519 compliance bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IEEE 519 compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk IEEE 519 compliance diambil kasus yang memuat IEEE 519 compliance, lalu IEEE 519 compliance dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IEEE 519 compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IEEE 519 compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk IEEE 519 compliance. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IEEE 519 compliance") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait IEEE 519 compliance" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan IEEE 519 compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk IEEE 519 compliance dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan IEEE 519 compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IEEE 519 compliance secara tepat dalam rangkaian model teoretis untuk IEEE 519 compliance. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IEEE 519 compliance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan IEEE 519 compliance dalam model teoretis untuk IEEE 519 compliance</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IEEE 519 compliance, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (IEEE 519 compliance) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk IEEE 519 compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IEEE 519 compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IEEE 519 compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk IEEE 519 compliance yang memuat IEEE 519 compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada IEEE 519 compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IEEE 519 compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IEEE 519 compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk IEEE 519 compliance. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang IEEE 519 compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang IEEE 519 compliance" sebagai bekal masuk; tanpa bekal itu, IEEE 519 compliance kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk IEEE 519 compliance untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada active/passive filter design". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IEEE 519 compliance ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Besaran dan hubungan kunci pada active/passive filter design</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian active/passive filter design dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar active/passive filter design; Bukti, data, dan contoh pendukung active/passive filter design; Teknik pengukuran yang terkait dengan active/passive filter design. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada active/passive filter design sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian active/passive filter design dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian besaran dan hubungan kunci pada active/passive filter design. Pada akhir subbab, pembaca sanggup membedakan active/passive filter design dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada active/passive filter design.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian active/passive filter design dalam besaran dan hubungan kunci pada active/passive filter design</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti active/passive filter design sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — active/passive filter design — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada active/passive filter design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur active/passive filter design diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi active/passive filter design pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus active/passive filter design dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada active/passive filter design, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data active/passive filter design yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang active/passive filter design dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada active/passive filter design. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, active/passive filter design meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada active/passive filter design. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil active/passive filter design sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian besaran dan hubungan kunci pada active/passive filter design. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada active/passive filter design</li>
    <li>Pokok hubungan dasar active/passive filter design pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — active/passive filter design — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada active/passive filter design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada active/passive filter design. Ruang subbab sebelumnya ("Pengertian active/passive filter design dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian active/passive filter design dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian besaran dan hubungan kunci pada active/passive filter design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada active/passive filter design</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung active/passive filter design pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti active/passive filter design sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur active/passive filter design diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi active/passive filter design pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus active/passive filter design dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada active/passive filter design, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data active/passive filter design yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang active/passive filter design dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada active/passive filter design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar active/passive filter design") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil active/passive filter design sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian besaran dan hubungan kunci pada active/passive filter design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai active/passive filter design — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan active/passive filter design dalam besaran dan hubungan kunci pada active/passive filter design</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — active/passive filter design — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada active/passive filter design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada active/passive filter design diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada active/passive filter design. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung active/passive filter design") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada active/passive filter design dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada active/passive filter design, kekeliruan khas pembaca adalah tertukar antara active/passive filter design dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian besaran dan hubungan kunci pada active/passive filter design. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam active/passive filter design dalam besaran dan hubungan kunci pada active/passive filter design</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada active/passive filter design diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada active/passive filter design. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan active/passive filter design") dan subbab berikutnya ("Sintesis sementara mengenai active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada active/passive filter design dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian besaran dan hubungan kunci pada active/passive filter design. Pada akhir subbab, pembaca sanggup membedakan active/passive filter design dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada active/passive filter design.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai active/passive filter design dalam besaran dan hubungan kunci pada active/passive filter design</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada active/passive filter design. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada active/passive filter design untuk dipakai pada bab berikutnya, "Studi kasus: harmonic load flow pada sistem nyata". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Studi kasus: harmonic load flow pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian harmonic load flow dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar harmonic load flow; Bukti, data, dan contoh pendukung harmonic load flow; Penerapan harmonic load flow pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: harmonic load flow pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian harmonic load flow dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian studi kasus: harmonic load flow pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: harmonic load flow pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian harmonic load flow dalam studi kasus: harmonic load flow pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: harmonic load flow pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: harmonic load flow pada sistem nyata yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: harmonic load flow pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic load flow meletakkan bekal bagi seluruh rangkaian studi kasus: harmonic load flow pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian studi kasus: harmonic load flow pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: harmonic load flow pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: harmonic load flow pada sistem nyata</li>
    <li>Pokok hubungan dasar harmonic load flow pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: harmonic load flow pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: harmonic load flow pada sistem nyata diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: harmonic load flow pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian harmonic load flow dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian harmonic load flow dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: harmonic load flow pada sistem nyata dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada harmonic load flow, kekeliruan khas pembaca adalah tertukar antara harmonic load flow dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian studi kasus: harmonic load flow pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: harmonic load flow pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: harmonic load flow pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung harmonic load flow pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada studi kasus: harmonic load flow pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: harmonic load flow pada sistem nyata diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: harmonic load flow pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar harmonic load flow") dan subbab berikutnya ("Penerapan harmonic load flow pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan harmonic load flow pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: harmonic load flow pada sistem nyata dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan harmonic load flow pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian studi kasus: harmonic load flow pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic load flow — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic load flow pada kasus nyata dalam studi kasus: harmonic load flow pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: harmonic load flow pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: harmonic load flow pada sistem nyata diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: harmonic load flow pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung harmonic load flow") dan subbab berikutnya ("Batas keabsahan dan kegagalan model harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: harmonic load flow pada sistem nyata dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada harmonic load flow, kekeliruan khas pembaca adalah tertukar antara harmonic load flow dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian studi kasus: harmonic load flow pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: harmonic load flow pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: harmonic load flow pada sistem nyata</li>
    <li>Pokok kegagalan model harmonic load flow pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — harmonic load flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: harmonic load flow pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: harmonic load flow pada sistem nyata diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: harmonic load flow pada sistem nyata. Ruang subbab sebelumnya ("Penerapan harmonic load flow pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic load flow pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: harmonic load flow pada sistem nyata dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian studi kasus: harmonic load flow pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang harmonic load flow dalam studi kasus: harmonic load flow pada sistem nyata</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada studi kasus: harmonic load flow pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: harmonic load flow pada sistem nyata yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: harmonic load flow pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model harmonic load flow") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian studi kasus: harmonic load flow pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam harmonic load flow dalam studi kasus: harmonic load flow pada sistem nyata</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — harmonic load flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: harmonic load flow pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: harmonic load flow pada sistem nyata diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: harmonic load flow pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: harmonic load flow pada sistem nyata untuk dipakai pada bab berikutnya, "Teknik analisis terkait resonance detection". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan studi kasus: harmonic load flow pada sistem nyata dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teknik analisis terkait resonance detection</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui bukti, data, dan contoh pendukung resonance detection; Salah tafsir yang lazim mengenai resonance detection; Pertanyaan terbuka terkait resonance detection; Sejarah singkat pemahaman tentang resonance detection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait resonance detection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian teknik analisis terkait resonance detection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonance detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait resonance detection</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resonance detection pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait resonance detection dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resonance detection meletakkan bekal bagi seluruh rangkaian teknik analisis terkait resonance detection. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian teknik analisis terkait resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai resonance detection dalam teknik analisis terkait resonance detection</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonance detection sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Unsur istilah yang menyusunnya (resonance detection) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait resonance detection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonance detection diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonance detection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonance detection dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada resonance detection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonance detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonance detection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait resonance detection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resonance detection") dan subbab berikutnya ("Pertanyaan terbuka terkait resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonance detection sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada resonance detection rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait resonance detection. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian teknik analisis terkait resonance detection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonance detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resonance detection dalam teknik analisis terkait resonance detection</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonance detection sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonance detection diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonance detection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonance detection dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada resonance detection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonance detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonance detection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait resonance detection. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai resonance detection") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonance detection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian teknik analisis terkait resonance detection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonance detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resonance detection dalam teknik analisis terkait resonance detection</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (resonance detection) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait resonance detection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait resonance detection. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resonance detection") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait resonance detection dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian teknik analisis terkait resonance detection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonance detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resonance detection dalam teknik analisis terkait resonance detection</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait resonance detection. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang resonance detection") dan subbab berikutnya ("Sintesis sementara mengenai resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian teknik analisis terkait resonance detection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonance detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai resonance detection dalam teknik analisis terkait resonance detection</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait resonance detection. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait resonance detection untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang harmonic load flow". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait resonance detection dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Sejarah perkembangan pemahaman tentang harmonic load flow</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui pengertian harmonic load flow dan kedudukannya dalam bab ini; Mekanisme harmonic load flow langkah demi langkah; Salah tafsir yang lazim mengenai harmonic load flow; Sejarah singkat pemahaman tentang harmonic load flow. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang harmonic load flow sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian harmonic load flow dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic load flow. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic load flow — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian harmonic load flow dalam sejarah perkembangan pemahaman tentang harmonic load flow</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme harmonic load flow langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic load flow meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang harmonic load flow. Ke depan, hasilnya diteruskan ke "Mekanisme harmonic load flow langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme harmonic load flow langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic load flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme harmonic load flow langkah demi langkah dalam sejarah perkembangan pemahaman tentang harmonic load flow</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — harmonic load flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang harmonic load flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang harmonic load flow diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang harmonic load flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian harmonic load flow dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian harmonic load flow dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang harmonic load flow dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada harmonic load flow, kekeliruan khas pembaca adalah tertukar antara harmonic load flow dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic load flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic load flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai harmonic load flow dalam sejarah perkembangan pemahaman tentang harmonic load flow</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic load flow sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic load flow diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic load flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic load flow dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada harmonic load flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic load flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic load flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang harmonic load flow. Ruang subbab sebelumnya ("Mekanisme harmonic load flow langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme harmonic load flow langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic load flow sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada harmonic load flow rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang harmonic load flow. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic load flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic load flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang harmonic load flow dalam sejarah perkembangan pemahaman tentang harmonic load flow</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic load flow dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Pembaca dikenalkan pada kosakata pokoknya — harmonic load flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang harmonic load flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic load flow bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic load flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang harmonic load flow diambil kasus yang memuat harmonic load flow, lalu harmonic load flow dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic load flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic load flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang harmonic load flow. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai harmonic load flow") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan harmonic load flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang harmonic load flow dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan harmonic load flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic load flow secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic load flow. Pada akhir subbab, pembaca sanggup membedakan harmonic load flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang harmonic load flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan harmonic load flow dalam sejarah perkembangan pemahaman tentang harmonic load flow</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic load flow, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (harmonic load flow) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang harmonic load flow umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic load flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic load flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang harmonic load flow yang memuat harmonic load flow: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada harmonic load flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic load flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic load flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang harmonic load flow. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang harmonic load flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang harmonic load flow" sebagai bekal masuk; tanpa bekal itu, harmonic load flow kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang harmonic load flow untuk dipakai pada bab berikutnya, "Model teoretis untuk resonance detection". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada harmonic load flow ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk resonance detection</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme resonance detection langkah demi langkah; Salah tafsir yang lazim mengenai resonance detection; Pertanyaan terbuka terkait resonance detection; Sejarah singkat pemahaman tentang resonance detection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk resonance detection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme resonance detection langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian model teoretis untuk resonance detection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonance detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme resonance detection langkah demi langkah dalam model teoretis untuk resonance detection</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk resonance detection. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resonance detection meletakkan bekal bagi seluruh rangkaian model teoretis untuk resonance detection. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk resonance detection dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonance detection, kekeliruan khas pembaca adalah tertukar antara resonance detection dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian model teoretis untuk resonance detection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonance detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai resonance detection dalam model teoretis untuk resonance detection</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: Newton-Raphson konvergen kuadratik untuk aliran beban. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk resonance detection. Ruang subbab sebelumnya ("Mekanisme resonance detection langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme resonance detection langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk resonance detection dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonance detection, kekeliruan khas pembaca adalah tertukar antara resonance detection dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian model teoretis untuk resonance detection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonance detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resonance detection dalam model teoretis untuk resonance detection</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonance detection sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonance detection diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonance detection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonance detection dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada resonance detection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonance detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonance detection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk resonance detection. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai resonance detection") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonance detection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian model teoretis untuk resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resonance detection dalam model teoretis untuk resonance detection</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk resonance detection. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resonance detection") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan model teoretis untuk resonance detection dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian model teoretis untuk resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resonance detection dalam model teoretis untuk resonance detection</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk resonance detection. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk resonance detection untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami resonance detection". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Perbandingan pendekatan dalam memahami resonance detection</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme resonance detection langkah demi langkah; Bukti, data, dan contoh pendukung resonance detection; Batas keabsahan dan kegagalan model resonance detection; Pertanyaan terbuka terkait resonance detection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami resonance detection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme resonance detection langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian perbandingan pendekatan dalam memahami resonance detection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonance detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme resonance detection langkah demi langkah dalam perbandingan pendekatan dalam memahami resonance detection</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami resonance detection. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resonance detection meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami resonance detection. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami resonance detection dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resonance detection, kekeliruan khas pembaca adalah tertukar antara resonance detection dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian perbandingan pendekatan dalam memahami resonance detection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonance detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami resonance detection</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resonance detection pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami resonance detection. Ruang subbab sebelumnya ("Mekanisme resonance detection langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme resonance detection langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian perbandingan pendekatan dalam memahami resonance detection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonance detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami resonance detection</li>
    <li>Pokok kegagalan model resonance detection pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonance detection sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonance detection diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonance detection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonance detection dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada resonance detection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonance detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonance detection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami resonance detection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resonance detection") dan subbab berikutnya ("Pertanyaan terbuka terkait resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonance detection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian perbandingan pendekatan dalam memahami resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resonance detection dalam perbandingan pendekatan dalam memahami resonance detection</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Unsur istilah yang menyusunnya (resonance detection) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami resonance detection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami resonance detection. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resonance detection") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami resonance detection dengan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian perbandingan pendekatan dalam memahami resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resonance detection dalam perbandingan pendekatan dalam memahami resonance detection</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem Gauss-Seidel sederhana tetapi lambat konvergen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami resonance detection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resonance detection") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami resonance detection dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian perbandingan pendekatan dalam memahami resonance detection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonance detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan resonance detection dalam perbandingan pendekatan dalam memahami resonance detection</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: ETAP mensimulasikan aliran beban dan hubung singkat. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami resonance detection. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang resonance detection") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem matriks admitansi bus Ybus merangkum topologi jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada resonance detection ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian perbandingan pendekatan dalam memahami resonance detection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonance detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resonance detection dalam perbandingan pendekatan dalam memahami resonance detection</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonance detection sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonance detection diringkas oleh pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonance detection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonance detection dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada resonance detection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonance detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonance detection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami resonance detection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami resonance detection untuk dipakai pada bab berikutnya, "Pendalaman: active/passive filter design". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem matriks admitansi bus Ybus merangkum topologi jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonance detection sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendalaman: active/passive filter design</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui bukti, data, dan contoh pendukung active/passive filter design; Penerapan active/passive filter design pada kasus nyata; Batas keabsahan dan kegagalan model active/passive filter design; Salah tafsir yang lazim mengenai active/passive filter design. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: active/passive filter design sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian pendalaman: active/passive filter design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: active/passive filter design</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung active/passive filter design pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: active/passive filter design dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan active/passive filter design pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, active/passive filter design meletakkan bekal bagi seluruh rangkaian pendalaman: active/passive filter design. Ke depan, hasilnya diteruskan ke "Penerapan active/passive filter design pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan active/passive filter design pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian pendalaman: active/passive filter design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan active/passive filter design pada kasus nyata dalam pendalaman: active/passive filter design</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (active/passive filter design) diurai lebih dulu, sebab kekeliruan pada pendalaman: active/passive filter design umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: active/passive filter design. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung active/passive filter design") dan subbab berikutnya ("Batas keabsahan dan kegagalan model active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian pendalaman: active/passive filter design. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: active/passive filter design</li>
    <li>Pokok kegagalan model active/passive filter design pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti active/passive filter design sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — active/passive filter design — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: active/passive filter design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur active/passive filter design diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi active/passive filter design pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus active/passive filter design dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada active/passive filter design, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data active/passive filter design yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang active/passive filter design dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: active/passive filter design. Ruang subbab sebelumnya ("Penerapan active/passive filter design pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan active/passive filter design pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil active/passive filter design sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian pendalaman: active/passive filter design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai active/passive filter design — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai active/passive filter design dalam pendalaman: active/passive filter design</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — active/passive filter design — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: active/passive filter design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem ETAP mensimulasikan aliran beban dan hubung singkat diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: active/passive filter design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model active/passive filter design") dan subbab berikutnya ("Pertanyaan terbuka terkait active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks admitansi bus Ybus merangkum topologi jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian pendalaman: active/passive filter design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai active/passive filter design — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait active/passive filter design dalam pendalaman: active/passive filter design</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: active/passive filter design diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: active/passive filter design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai active/passive filter design") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pendalaman: active/passive filter design dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian pendalaman: active/passive filter design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan active/passive filter design dalam pendalaman: active/passive filter design</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (active/passive filter design) diurai lebih dulu, sebab kekeliruan pada pendalaman: active/passive filter design umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: active/passive filter design diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem Newton-Raphson konvergen kuadratik untuk aliran beban sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: active/passive filter design. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait active/passive filter design") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan pendalaman: active/passive filter design dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada active/passive filter design, kekeliruan khas pembaca adalah tertukar antara active/passive filter design dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian pendalaman: active/passive filter design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam active/passive filter design dalam pendalaman: active/passive filter design</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — active/passive filter design — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: active/passive filter design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: active/passive filter design. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: active/passive filter design untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang active/passive filter design". Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Batas keabsahan uraian tentang active/passive filter design</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar active/passive filter design; Bukti, data, dan contoh pendukung active/passive filter design; Penerapan active/passive filter design pada kasus nyata; Pertanyaan terbuka terkait active/passive filter design. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang active/passive filter design sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian batas keabsahan uraian tentang active/passive filter design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok active/passive filter design tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang active/passive filter design</li>
    <li>Pokok hubungan dasar active/passive filter design pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — active/passive filter design — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang active/passive filter design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Gauss-Seidel sederhana tetapi lambat konvergen diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang active/passive filter design. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, active/passive filter design meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang active/passive filter design. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian batas keabsahan uraian tentang active/passive filter design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai active/passive filter design — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang active/passive filter design</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung active/passive filter design pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang active/passive filter design. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar active/passive filter design") dan subbab berikutnya ("Penerapan active/passive filter design pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan active/passive filter design pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan active/passive filter design pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian batas keabsahan uraian tentang active/passive filter design. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan active/passive filter design pada kasus nyata dalam batas keabsahan uraian tentang active/passive filter design</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah active/passive filter design, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks active/passive filter design.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada active/passive filter design, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang active/passive filter design yang memuat active/passive filter design: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada active/passive filter design baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada active/passive filter design diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada active/passive filter design, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang active/passive filter design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung active/passive filter design") dan subbab berikutnya ("Pertanyaan terbuka terkait active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada active/passive filter design ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem per-unit menyederhanakan jaringan bertingkat tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian batas keabsahan uraian tentang active/passive filter design. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait active/passive filter design dalam batas keabsahan uraian tentang active/passive filter design</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: active/passive filter design dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — active/passive filter design — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang active/passive filter design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada active/passive filter design bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal active/passive filter design dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang active/passive filter design diambil kasus yang memuat active/passive filter design, lalu active/passive filter design dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data active/passive filter design dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga active/passive filter design harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang active/passive filter design. Ruang subbab sebelumnya ("Penerapan active/passive filter design pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan active/passive filter design pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan active/passive filter design", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang active/passive filter design dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan active/passive filter design</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan active/passive filter design secara tepat dalam rangkaian batas keabsahan uraian tentang active/passive filter design. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil active/passive filter design dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan active/passive filter design dalam batas keabsahan uraian tentang active/passive filter design</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti active/passive filter design sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — active/passive filter design — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang active/passive filter design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur active/passive filter design diringkas oleh pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi active/passive filter design pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus active/passive filter design dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada active/passive filter design, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data active/passive filter design yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang active/passive filter design dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang active/passive filter design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait active/passive filter design") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait active/passive filter design" sebagai bekal masuk; tanpa bekal itu, active/passive filter design kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang active/passive filter design untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang harmonic penetration". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil active/passive filter design sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada active/passive filter design rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang active/passive filter design. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Newton-Raphson konvergen kuadratik untuk aliran beban, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sejarah perkembangan pemahaman tentang harmonic penetration</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui besaran penentu dan hubungan dasar harmonic penetration; Bukti, data, dan contoh pendukung harmonic penetration; Penerapan harmonic penetration pada kasus nyata; Batas keabsahan dan kegagalan model harmonic penetration. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang harmonic penetration sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic penetration. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil harmonic penetration dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang harmonic penetration</li>
    <li>Pokok hubungan dasar harmonic penetration pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic penetration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — sistem per-unit menyederhanakan jaringan bertingkat tegangan. Unsur istilah yang menyusunnya (harmonic penetration) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang harmonic penetration umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic penetration bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic penetration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang harmonic penetration diambil kasus yang memuat harmonic penetration, lalu harmonic penetration dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic penetration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic penetration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang harmonic penetration. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, harmonic penetration meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang harmonic penetration. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang harmonic penetration dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada harmonic penetration, kekeliruan khas pembaca adalah tertukar antara harmonic penetration dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic penetration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic penetration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang harmonic penetration</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung harmonic penetration pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: bus slack, bus PV, dan bus PQ dalam studi aliran daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic penetration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Pembaca dikenalkan pada kosakata pokoknya — harmonic penetration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang harmonic penetration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic penetration diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic penetration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic penetration dari awal sampai akhir: rumusan soal, penerapan pakem Newton-Raphson konvergen kuadratik untuk aliran beban pada harmonic penetration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic penetration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic penetration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang harmonic penetration. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar harmonic penetration") dan subbab berikutnya ("Penerapan harmonic penetration pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar harmonic penetration" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan harmonic penetration pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic penetration sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan harmonic penetration pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic penetration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic penetration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan harmonic penetration pada kasus nyata dalam sejarah perkembangan pemahaman tentang harmonic penetration</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic penetration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Istilah penyusunnya — harmonic penetration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang harmonic penetration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic penetration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic penetration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang harmonic penetration yang memuat harmonic penetration: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada harmonic penetration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic penetration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic penetration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang harmonic penetration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung harmonic penetration") dan subbab berikutnya ("Batas keabsahan dan kegagalan model harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung harmonic penetration" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada harmonic penetration ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ETAP mensimulasikan aliran beban dan hubung singkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic penetration. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok harmonic penetration tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang harmonic penetration</li>
    <li>Pokok kegagalan model harmonic penetration pada subbab ini</li>
    <li>Kerangka: ETAP mensimulasikan aliran beban dan hubung singkat; kerangka kerja terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: harmonic penetration dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — ETAP mensimulasikan aliran beban dan hubung singkat. Pembaca dikenalkan pada kosakata pokoknya — harmonic penetration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang harmonic penetration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada harmonic penetration bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal harmonic penetration dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang harmonic penetration diambil kasus yang memuat harmonic penetration, lalu harmonic penetration dikerjakan mengikuti pakem matriks admitansi bus Ybus merangkum topologi jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data harmonic penetration dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga harmonic penetration harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang harmonic penetration. Ruang subbab sebelumnya ("Penerapan harmonic penetration pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan harmonic penetration pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang harmonic penetration dengan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic penetration. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai harmonic penetration — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait harmonic penetration dalam sejarah perkembangan pemahaman tentang harmonic penetration</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah harmonic penetration, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — harmonic penetration — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang harmonic penetration, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks harmonic penetration.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada harmonic penetration, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang harmonic penetration yang memuat harmonic penetration: diketahui dan ditanyakan ditulis lebih dulu, pakem Newton-Raphson konvergen kuadratik untuk aliran beban diterapkan pada harmonic penetration baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada harmonic penetration diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada harmonic penetration, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang harmonic penetration dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model harmonic penetration") dan subbab berikutnya ("Sejarah singkat pemahaman tentang harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model harmonic penetration" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang harmonic penetration", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang harmonic penetration</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan harmonic penetration secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang harmonic penetration. Pada akhir subbab, pembaca sanggup membedakan harmonic penetration dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang harmonic penetration.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang harmonic penetration dalam sejarah perkembangan pemahaman tentang harmonic penetration</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti harmonic penetration sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Istilah penyusunnya — harmonic penetration — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang harmonic penetration. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur harmonic penetration diringkas oleh pakem kelompok berikut: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi harmonic penetration pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus harmonic penetration dari awal sampai akhir: rumusan soal, penerapan pakem ETAP mensimulasikan aliran beban dan hubung singkat pada harmonic penetration, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data harmonic penetration yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang harmonic penetration dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang harmonic penetration. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait harmonic penetration") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait harmonic penetration" sebagai bekal masuk; tanpa bekal itu, harmonic penetration kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang harmonic penetration untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang resonance detection". Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil harmonic penetration sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Salah tafsir yang lazim tentang resonance detection</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme resonance detection langkah demi langkah; Penerapan resonance detection pada kasus nyata; Pertanyaan terbuka terkait resonance detection; Teknik pengukuran yang terkait dengan resonance detection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang resonance detection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme resonance detection langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian salah tafsir yang lazim tentang resonance detection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resonance detection tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme resonance detection langkah demi langkah dalam salah tafsir yang lazim tentang resonance detection</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; dimensi hitung terkait: sistem per-unit menyederhanakan jaringan bertingkat tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonance detection sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonance detection diringkas oleh pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonance detection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonance detection dari awal sampai akhir: rumusan soal, penerapan pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya pada resonance detection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonance detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonance detection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang resonance detection. Ruang subbab berikutnya ("Penerapan resonance detection pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resonance detection meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang resonance detection. Ke depan, hasilnya diteruskan ke "Penerapan resonance detection pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Gauss-Seidel sederhana tetapi lambat konvergen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonance detection sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada resonance detection rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang resonance detection. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ETAP mensimulasikan aliran beban dan hubung singkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan resonance detection pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian salah tafsir yang lazim tentang resonance detection. Pada akhir subbab, pembaca sanggup membedakan resonance detection dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang resonance detection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan resonance detection pada kasus nyata dalam salah tafsir yang lazim tentang resonance detection</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Gauss-Seidel sederhana tetapi lambat konvergen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang resonance detection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme resonance detection langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme resonance detection langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada resonance detection ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Gauss-Seidel sederhana tetapi lambat konvergen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian salah tafsir yang lazim tentang resonance detection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonance detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resonance detection dalam salah tafsir yang lazim tentang resonance detection</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resonance detection sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Unsur istilah yang menyusunnya (resonance detection) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang resonance detection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resonance detection diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resonance detection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resonance detection dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada resonance detection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resonance detection yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resonance detection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang resonance detection. Ruang subbab sebelumnya ("Penerapan resonance detection pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan resonance detection pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem ETAP mensimulasikan aliran beban dan hubung singkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resonance detection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian salah tafsir yang lazim tentang resonance detection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resonance detection dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan resonance detection dalam salah tafsir yang lazim tentang resonance detection</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Istilah penyusunnya — resonance detection — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang resonance detection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Newton-Raphson konvergen kuadratik untuk aliran beban. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang resonance detection. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resonance detection") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Gauss-Seidel sederhana tetapi lambat konvergen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada resonance detection ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Newton-Raphson konvergen kuadratik untuk aliran beban); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian salah tafsir yang lazim tentang resonance detection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonance detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resonance detection dalam salah tafsir yang lazim tentang resonance detection</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resonance detection, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Unsur istilah yang menyusunnya (resonance detection) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang resonance detection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resonance detection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resonance detection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang resonance detection yang memuat resonance detection: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan diterapkan pada resonance detection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resonance detection diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resonance detection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang resonance detection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan resonance detection") dan subbab berikutnya ("Sintesis sementara mengenai resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai resonance detection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem ETAP mensimulasikan aliran beban dan hubung singkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai resonance detection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resonance detection secara tepat dalam rangkaian salah tafsir yang lazim tentang resonance detection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resonance detection — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai resonance detection dalam salah tafsir yang lazim tentang resonance detection</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: Gauss-Seidel sederhana tetapi lambat konvergen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resonance detection dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — resonance detection — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang resonance detection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resonance detection bertumpu pada pakem kelompok ini: matriks admitansi bus Ybus merangkum topologi jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resonance detection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang resonance detection diambil kasus yang memuat resonance detection, lalu resonance detection dikerjakan mengikuti pakem ETAP mensimulasikan aliran beban dan hubung singkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resonance detection dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resonance detection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang resonance detection. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam resonance detection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam resonance detection" sebagai bekal masuk; tanpa bekal itu, resonance detection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang resonance detection untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design". Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang resonance detection dengan pakem Newton-Raphson konvergen kuadratik untuk aliran beban; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Harmonic Analysis dan Filter Design" (Bidang Kelistrikan, cabang Sistem Tenaga, Pembangkit, dan Distribusi, kelompok Analisis Sistem Tenaga). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: bus slack, bus PV, dan bus PQ dalam studi aliran daya; kerangka kerja terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design dengan pakem matriks admitansi bus Ybus merangkum topologi jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: matriks admitansi bus Ybus merangkum topologi jaringan; dimensi hitung terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — bus slack, bus PV, dan bus PQ dalam studi aliran daya. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: ETAP mensimulasikan aliran beban dan hubung singkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design dengan pakem Gauss-Seidel sederhana tetapi lambat konvergen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: Newton-Raphson konvergen kuadratik untuk aliran beban</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: bus slack, bus PV, dan bus PQ dalam studi aliran daya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: matriks admitansi bus Ybus merangkum topologi jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem Newton-Raphson konvergen kuadratik untuk aliran beban; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks admitansi bus Ybus merangkum topologi jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Newton-Raphson konvergen kuadratik untuk aliran beban; kerangka kerja terkait: ETAP mensimulasikan aliran beban dan hubung singkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Analisis Sistem Tenaga: matriks admitansi bus Ybus merangkum topologi jaringan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: sistem per-unit menyederhanakan jaringan bertingkat tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Gauss-Seidel sederhana tetapi lambat konvergen pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Tenaga, Pembangkit, dan Distribusi ditopang oleh pakem bus slack, bus PV, dan bus PQ dalam studi aliran daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem per-unit menyederhanakan jaringan bertingkat tegangan; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Analisis Sistem Tenaga — Newton-Raphson konvergen kuadratik untuk aliran beban. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Gauss-Seidel sederhana tetapi lambat konvergen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sistem per-unit menyederhanakan jaringan bertingkat tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Tenaga, Pembangkit, dan Distribusi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design dengan pakem ETAP mensimulasikan aliran beban dan hubung singkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Gauss-Seidel sederhana tetapi lambat konvergen; dimensi hitung terkait: matriks admitansi bus Ybus merangkum topologi jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Analisis Sistem Tenaga: Gauss-Seidel sederhana tetapi lambat konvergen. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ETAP mensimulasikan aliran beban dan hubung singkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks admitansi bus Ybus merangkum topologi jaringan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: harmonic Analysis dan Filter Design dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Analisis Sistem Tenaga. Pada peta cabang Sistem Tenaga, Pembangkit, dan Distribusi, pokok ini bertumpu pada pakem Newton-Raphson konvergen kuadratik untuk aliran beban dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
