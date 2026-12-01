<h1>PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</h1>

<h2>Daftar Bab Buku 74</h2>

<p><strong>Batas Cakupan:</strong> Aksi kontrol P, I, D dan kombinasi PI, PD, PID; efek terhadap rise time, overshoot, steady-state error; PID dua-derajat kebebasan (2-DOF) pengantar; struktur industrial (series/parallel); penalaan: Ziegler–Nichols (ultimate gain dan kurva reaksi), Cohen–Coon, IMC/lambda tuning pengantar; masalah integral windup dan anti-windup; derivative kick dan filter derivative; modifikasi PID (setpoint weighting); penalaan lapangan dan bump test; kriteria kualitas loop industri (IAE/ITAE sekilas). TIDAK membahas teori kendali modern keadaan (milik Buku 75 (Kontrol Mekatronika dan Robotika)), tidak membahas kendali proses multi-loop (milik Buku 79 (Kontrol Mekatronika dan Robotika)), dan tidak membahas implementasi PID di PLC (milik Buku 19 di rumpun PLC, SCADA, dan Otomasi Pabrik)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang derivative kick dan filter derivative". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Salah tafsir yang lazim tentang derivative kick dan filter derivative</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar derivative kick dan filter derivative; Bukti, data, dan contoh pendukung derivative kick dan filter derivative; Batas keabsahan dan kegagalan model derivative kick dan filter derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang derivative kick dan filter derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang derivative kick dan filter derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil derivative kick dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian derivative kick dalam salah tafsir yang lazim tentang derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang derivative kick dan filter derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, derivative kick dan filter derivative meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang derivative kick dan filter derivative. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang derivative kick dan filter derivative dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang derivative kick dan filter derivative</li>
    <li>Pokok hubungan dasar derivative kick pada subbab ini</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang derivative kick dan filter derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang derivative kick dan filter derivative dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada derivative kick dan filter derivative, kekeliruan khas pembaca adalah tertukar antara derivative kick dan filter derivative, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang derivative kick dan filter derivative</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung derivative kick pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang derivative kick dan filter derivative. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") dan subbab berikutnya ("Batas keabsahan dan kegagalan model derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang derivative kick dan filter derivative dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang derivative kick dan filter derivative</li>
    <li>Pokok kegagalan model derivative kick pada subbab ini</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang derivative kick dan filter derivative. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung derivative kick dan filter derivative") dan subbab berikutnya ("Sejarah singkat pemahaman tentang derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang derivative kick dan filter derivative dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang derivative kick dalam salah tafsir yang lazim tentang derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang derivative kick dan filter derivative. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model derivative kick dan filter derivative") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam derivative kick dalam salah tafsir yang lazim tentang derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang derivative kick dan filter derivative. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang derivative kick dan filter derivative untuk dipakai pada bab berikutnya, "Mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian aksi kontrol P, I, D dan kombinasi PI, PD, PID dan kedudukannya dalam bab ini; Penerapan aksi kontrol P, I, D dan kombinasi PI, PD, PID pada kasus nyata; Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID; Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aksi kontrol P, I, D dan kombinasi PI, PD, PID dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aksi kontrol P dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — aksi kontrol P; kombinasi PI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab berikutnya ("Penerapan aksi kontrol P, I, D dan kombinasi PI, PD, PID pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aksi kontrol P, I, D dan kombinasi PI, PD, PID meletakkan bekal bagi seluruh rangkaian mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ke depan, hasilnya diteruskan ke "Penerapan aksi kontrol P, I, D dan kombinasi PI, PD, PID pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aksi kontrol P, I, D dan kombinasi PI, PD, PID pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aksi kontrol P tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aksi kontrol P dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Pokok PID pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Pengertian aksi kontrol P, I, D dan kombinasi PI, PD, PID dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aksi kontrol P, I, D dan kombinasi PI, PD, PID dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aksi kontrol P, I, D dan kombinasi PI, PD, PID ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aksi kontrol P tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kegagalan model aksi kontrol P pada subbab ini</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Penerapan aksi kontrol P, I, D dan kombinasi PI, PD, PID pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aksi kontrol P, I, D dan kombinasi PI, PD, PID pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aksi kontrol P dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aksi kontrol P, I, D dan kombinasi PI, PD, PID diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aksi kontrol P, I, D dan kombinasi PI, PD, PID pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aksi kontrol P dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aksi kontrol P yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aksi kontrol P, I, D dan kombinasi PI, PD, PID rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aksi kontrol P dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aksi kontrol P dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aksi kontrol P, I, D dan kombinasi PI, PD, PID untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami struktur industrial (series/parallel)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Perbandingan pendekatan dalam memahami struktur industrial (series/parallel)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian struktur industrial (series/parallel) dan kedudukannya dalam bab ini; Mekanisme struktur industrial (series/parallel) langkah demi langkah; Penerapan struktur industrial (series/parallel) pada kasus nyata; Pertanyaan terbuka terkait struktur industrial (series/parallel). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami struktur industrial (series/parallel) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian struktur industrial (series/parallel) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil struktur industrial (series/parallel) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian struktur industrial (series/parallel) dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: struktur industrial (series/parallel) dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — struktur industrial (series/parallel) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada struktur industrial (series/parallel) bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal struktur industrial (series/parallel) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami struktur industrial (series/parallel) diambil kasus yang memuat struktur industrial (series/parallel), lalu struktur industrial (series/parallel) dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data struktur industrial (series/parallel) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga struktur industrial (series/parallel) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami struktur industrial (series/parallel) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme struktur industrial (series/parallel) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, struktur industrial (series/parallel) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Ke depan, hasilnya diteruskan ke "Mekanisme struktur industrial (series/parallel) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami struktur industrial (series/parallel) dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme struktur industrial (series/parallel) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Pada akhir subbab, pembaca sanggup membedakan struktur industrial (series/parallel) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme struktur industrial (series/parallel) langkah demi langkah dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel)</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti struktur industrial (series/parallel) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — struktur industrial (series/parallel) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur struktur industrial (series/parallel) diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi struktur industrial (series/parallel) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus struktur industrial (series/parallel) dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada struktur industrial (series/parallel), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data struktur industrial (series/parallel) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang struktur industrial (series/parallel) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Ruang subbab sebelumnya ("Pengertian struktur industrial (series/parallel) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan struktur industrial (series/parallel) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian struktur industrial (series/parallel) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan struktur industrial (series/parallel) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil struktur industrial (series/parallel) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada struktur industrial (series/parallel) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan struktur industrial (series/parallel) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil struktur industrial (series/parallel) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan struktur industrial (series/parallel) pada kasus nyata dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel)</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti struktur industrial (series/parallel) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (struktur industrial (series/parallel)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami struktur industrial (series/parallel) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur struktur industrial (series/parallel) diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi struktur industrial (series/parallel) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus struktur industrial (series/parallel) dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada struktur industrial (series/parallel), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data struktur industrial (series/parallel) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang struktur industrial (series/parallel) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami struktur industrial (series/parallel) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme struktur industrial (series/parallel) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait struktur industrial (series/parallel)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme struktur industrial (series/parallel) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait struktur industrial (series/parallel)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil struktur industrial (series/parallel) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada struktur industrial (series/parallel) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait struktur industrial (series/parallel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok struktur industrial (series/parallel) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait struktur industrial (series/parallel) dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel)</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti struktur industrial (series/parallel) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — struktur industrial (series/parallel) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami struktur industrial (series/parallel), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur struktur industrial (series/parallel) diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi struktur industrial (series/parallel) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus struktur industrial (series/parallel) dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada struktur industrial (series/parallel), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data struktur industrial (series/parallel) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang struktur industrial (series/parallel) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Ruang subbab sebelumnya ("Penerapan struktur industrial (series/parallel) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan struktur industrial (series/parallel)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan struktur industrial (series/parallel) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan struktur industrial (series/parallel)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil struktur industrial (series/parallel) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan struktur industrial (series/parallel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok struktur industrial (series/parallel) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan struktur industrial (series/parallel) dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti struktur industrial (series/parallel) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — struktur industrial (series/parallel) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur struktur industrial (series/parallel) diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi struktur industrial (series/parallel) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus struktur industrial (series/parallel) dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada struktur industrial (series/parallel), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data struktur industrial (series/parallel) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang struktur industrial (series/parallel) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait struktur industrial (series/parallel)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait struktur industrial (series/parallel)" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami struktur industrial (series/parallel) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil struktur industrial (series/parallel) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada struktur industrial (series/parallel) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami struktur industrial (series/parallel). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme masalah integral windup dan anti-windup langkah demi langkah; Batas keabsahan dan kegagalan model masalah integral windup dan anti-windup; Pertanyaan terbuka terkait masalah integral windup dan anti-windup; Sejarah singkat pemahaman tentang masalah integral windup dan anti-windup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme masalah integral windup dan anti-windup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai masalah integral windup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme masalah integral windup dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah integral windup dan anti-windup dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — masalah integral windup; anti-windup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah integral windup dan anti-windup bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah integral windup dan anti-windup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup diambil kasus yang memuat masalah integral windup, lalu masalah integral windup dan anti-windup dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah integral windup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah integral windup dan anti-windup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, masalah integral windup dan anti-windup meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada masalah integral windup dan anti-windup, kekeliruan khas pembaca adalah tertukar antara masalah integral windup dan anti-windup, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok masalah integral windup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup</li>
    <li>Pokok kegagalan model masalah integral windup pada subbab ini</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah masalah integral windup dan anti-windup, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — masalah integral windup; anti-windup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks masalah integral windup dan anti-windup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada masalah integral windup dan anti-windup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup yang memuat masalah integral windup: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada masalah integral windup dan anti-windup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada masalah integral windup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada masalah integral windup dan anti-windup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Ruang subbab sebelumnya ("Mekanisme masalah integral windup dan anti-windup langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme masalah integral windup dan anti-windup langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil masalah integral windup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait masalah integral windup dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah masalah integral windup dan anti-windup, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — masalah integral windup; anti-windup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks masalah integral windup dan anti-windup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada masalah integral windup dan anti-windup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup yang memuat masalah integral windup: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada masalah integral windup dan anti-windup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada masalah integral windup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada masalah integral windup dan anti-windup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model masalah integral windup dan anti-windup") dan subbab berikutnya ("Sejarah singkat pemahaman tentang masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model masalah integral windup dan anti-windup" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai masalah integral windup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang masalah integral windup dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah integral windup dan anti-windup dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — masalah integral windup; anti-windup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah integral windup dan anti-windup bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah integral windup dan anti-windup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup diambil kasus yang memuat masalah integral windup, lalu masalah integral windup dan anti-windup dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah integral windup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah integral windup dan anti-windup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait masalah integral windup dan anti-windup") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait masalah integral windup dan anti-windup" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok masalah integral windup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan masalah integral windup dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti masalah integral windup dan anti-windup sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — masalah integral windup; anti-windup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur masalah integral windup dan anti-windup diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi masalah integral windup dan anti-windup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus masalah integral windup dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada masalah integral windup dan anti-windup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data masalah integral windup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang masalah integral windup dan anti-windup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang masalah integral windup dan anti-windup" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil masalah integral windup dan anti-windup sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada masalah integral windup dan anti-windup rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami masalah integral windup dan anti-windup. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian PID dua-derajat kebebasan (2-DOF) pengantar dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PID dua-derajat kebebasan (2-DOF) pengantar; Mekanisme PID dua-derajat kebebasan (2-DOF) pengantar langkah demi langkah; Bukti, data, dan contoh pendukung PID dua-derajat kebebasan (2-DOF) pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID dua-derajat kebebasan (2-DOF) pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Pada akhir subbab, pembaca sanggup membedakan PID dua-derajat kebebasan (2-DOF) pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID dua-derajat kebebasan (2-DOF) pengantar dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID dua-derajat kebebasan (2-DOF) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — PID dua-derajat kebebasan (2-DOF) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID dua-derajat kebebasan (2-DOF) pengantar bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID dua-derajat kebebasan (2-DOF) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar diambil kasus yang memuat PID dua-derajat kebebasan (2-DOF) pengantar, lalu PID dua-derajat kebebasan (2-DOF) pengantar dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID dua-derajat kebebasan (2-DOF) pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID dua-derajat kebebasan (2-DOF) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID dua-derajat kebebasan (2-DOF) pengantar meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PID dua-derajat kebebasan (2-DOF) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PID dua-derajat kebebasan (2-DOF) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID dua-derajat kebebasan (2-DOF) pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Pokok hubungan dasar PID dua-derajat kebebasan (2-DOF) pengantar pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID dua-derajat kebebasan (2-DOF) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — PID dua-derajat kebebasan (2-DOF) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID dua-derajat kebebasan (2-DOF) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID dua-derajat kebebasan (2-DOF) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar yang memuat PID dua-derajat kebebasan (2-DOF) pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada PID dua-derajat kebebasan (2-DOF) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID dua-derajat kebebasan (2-DOF) pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID dua-derajat kebebasan (2-DOF) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Ruang subbab sebelumnya ("Pengertian PID dua-derajat kebebasan (2-DOF) pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme PID dua-derajat kebebasan (2-DOF) pengantar langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID dua-derajat kebebasan (2-DOF) pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme PID dua-derajat kebebasan (2-DOF) pengantar langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PID dua-derajat kebebasan (2-DOF) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme PID dua-derajat kebebasan (2-DOF) pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID dua-derajat kebebasan (2-DOF) pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PID dua-derajat kebebasan (2-DOF) pengantar langkah demi langkah dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID dua-derajat kebebasan (2-DOF) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (PID dua-derajat kebebasan (2-DOF) pengantar) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID dua-derajat kebebasan (2-DOF) pengantar bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID dua-derajat kebebasan (2-DOF) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar diambil kasus yang memuat PID dua-derajat kebebasan (2-DOF) pengantar, lalu PID dua-derajat kebebasan (2-DOF) pengantar dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID dua-derajat kebebasan (2-DOF) pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID dua-derajat kebebasan (2-DOF) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PID dua-derajat kebebasan (2-DOF) pengantar") dan subbab berikutnya ("Bukti, data, dan contoh pendukung PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PID dua-derajat kebebasan (2-DOF) pengantar" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PID dua-derajat kebebasan (2-DOF) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID dua-derajat kebebasan (2-DOF) pengantar, kekeliruan khas pembaca adalah tertukar antara PID dua-derajat kebebasan (2-DOF) pengantar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung PID dua-derajat kebebasan (2-DOF) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID dua-derajat kebebasan (2-DOF) pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PID dua-derajat kebebasan (2-DOF) pengantar pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID dua-derajat kebebasan (2-DOF) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — PID dua-derajat kebebasan (2-DOF) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID dua-derajat kebebasan (2-DOF) pengantar diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID dua-derajat kebebasan (2-DOF) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID dua-derajat kebebasan (2-DOF) pengantar dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada PID dua-derajat kebebasan (2-DOF) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID dua-derajat kebebasan (2-DOF) pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID dua-derajat kebebasan (2-DOF) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Ruang subbab sebelumnya ("Mekanisme PID dua-derajat kebebasan (2-DOF) pengantar langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PID dua-derajat kebebasan (2-DOF) pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PID dua-derajat kebebasan (2-DOF) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID dua-derajat kebebasan (2-DOF) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai PID dua-derajat kebebasan (2-DOF) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID dua-derajat kebebasan (2-DOF) pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PID dua-derajat kebebasan (2-DOF) pengantar dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID dua-derajat kebebasan (2-DOF) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — PID dua-derajat kebebasan (2-DOF) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID dua-derajat kebebasan (2-DOF) pengantar diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID dua-derajat kebebasan (2-DOF) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID dua-derajat kebebasan (2-DOF) pengantar dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada PID dua-derajat kebebasan (2-DOF) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID dua-derajat kebebasan (2-DOF) pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID dua-derajat kebebasan (2-DOF) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PID dua-derajat kebebasan (2-DOF) pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PID dua-derajat kebebasan (2-DOF) pengantar" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PID dua-derajat kebebasan (2-DOF) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID dua-derajat kebebasan (2-DOF) pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID dua-derajat kebebasan (2-DOF) pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang PID dua-derajat kebebasan (2-DOF) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Pada akhir subbab, pembaca sanggup membedakan PID dua-derajat kebebasan (2-DOF) pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PID dua-derajat kebebasan (2-DOF) pengantar dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID dua-derajat kebebasan (2-DOF) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — PID dua-derajat kebebasan (2-DOF) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID dua-derajat kebebasan (2-DOF) pengantar diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID dua-derajat kebebasan (2-DOF) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID dua-derajat kebebasan (2-DOF) pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada PID dua-derajat kebebasan (2-DOF) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID dua-derajat kebebasan (2-DOF) pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID dua-derajat kebebasan (2-DOF) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PID dua-derajat kebebasan (2-DOF) pengantar") dan subbab berikutnya ("Sintesis sementara mengenai PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PID dua-derajat kebebasan (2-DOF) pengantar" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PID dua-derajat kebebasan (2-DOF) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID dua-derajat kebebasan (2-DOF) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai PID dua-derajat kebebasan (2-DOF) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID dua-derajat kebebasan (2-DOF) pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PID dua-derajat kebebasan (2-DOF) pengantar dalam perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID dua-derajat kebebasan (2-DOF) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — PID dua-derajat kebebasan (2-DOF) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID dua-derajat kebebasan (2-DOF) pengantar bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID dua-derajat kebebasan (2-DOF) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar diambil kasus yang memuat PID dua-derajat kebebasan (2-DOF) pengantar, lalu PID dua-derajat kebebasan (2-DOF) pengantar dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID dua-derajat kebebasan (2-DOF) pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID dua-derajat kebebasan (2-DOF) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PID dua-derajat kebebasan (2-DOF) pengantar" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami derivative kick dan filter derivative". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami PID dua-derajat kebebasan (2-DOF) pengantar dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perbandingan pendekatan dalam memahami derivative kick dan filter derivative</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar derivative kick dan filter derivative; Penerapan derivative kick dan filter derivative pada kasus nyata; Salah tafsir yang lazim mengenai derivative kick dan filter derivative; Pertanyaan terbuka terkait derivative kick dan filter derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami derivative kick dan filter derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative</li>
    <li>Pokok hubungan dasar derivative kick pada subbab ini</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Ruang subbab berikutnya ("Penerapan derivative kick dan filter derivative pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, derivative kick dan filter derivative meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Ke depan, hasilnya diteruskan ke "Penerapan derivative kick dan filter derivative pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada derivative kick dan filter derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan derivative kick dan filter derivative pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan derivative kick dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami derivative kick dan filter derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") dan subbab berikutnya ("Salah tafsir yang lazim mengenai derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami derivative kick dan filter derivative dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada derivative kick dan filter derivative, kekeliruan khas pembaca adalah tertukar antara derivative kick dan filter derivative, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil derivative kick dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai derivative kick dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Ruang subbab sebelumnya ("Penerapan derivative kick dan filter derivative pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan derivative kick dan filter derivative pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada derivative kick dan filter derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait derivative kick dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai derivative kick dan filter derivative") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan derivative kick dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami derivative kick dan filter derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait derivative kick dan filter derivative") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami derivative kick dan filter derivative dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada derivative kick dan filter derivative, kekeliruan khas pembaca adalah tertukar antara derivative kick dan filter derivative, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil derivative kick dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam derivative kick dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derivative kick dan filter derivative, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derivative kick dan filter derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derivative kick dan filter derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami derivative kick dan filter derivative yang memuat derivative kick: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada derivative kick dan filter derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derivative kick diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derivative kick dan filter derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami derivative kick dan filter derivative. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami derivative kick dan filter derivative untuk dipakai pada bab berikutnya, "Teknik analisis terkait masalah integral windup dan anti-windup". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teknik analisis terkait masalah integral windup dan anti-windup</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian masalah integral windup dan anti-windup dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar masalah integral windup dan anti-windup; Penerapan masalah integral windup dan anti-windup pada kasus nyata; Salah tafsir yang lazim mengenai masalah integral windup dan anti-windup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait masalah integral windup dan anti-windup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian masalah integral windup dan anti-windup dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian teknik analisis terkait masalah integral windup dan anti-windup. Pada akhir subbab, pembaca sanggup membedakan masalah integral windup dari anti-windup dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait masalah integral windup dan anti-windup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian masalah integral windup dalam teknik analisis terkait masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah integral windup dan anti-windup dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — masalah integral windup; anti-windup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait masalah integral windup dan anti-windup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah integral windup dan anti-windup bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah integral windup dan anti-windup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait masalah integral windup dan anti-windup diambil kasus yang memuat masalah integral windup, lalu masalah integral windup dan anti-windup dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah integral windup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah integral windup dan anti-windup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait masalah integral windup dan anti-windup. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, masalah integral windup dan anti-windup meletakkan bekal bagi seluruh rangkaian teknik analisis terkait masalah integral windup dan anti-windup. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait masalah integral windup dan anti-windup dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian teknik analisis terkait masalah integral windup dan anti-windup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok masalah integral windup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait masalah integral windup dan anti-windup</li>
    <li>Pokok hubungan dasar masalah integral windup pada subbab ini</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti masalah integral windup dan anti-windup sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (masalah integral windup; anti-windup) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait masalah integral windup dan anti-windup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur masalah integral windup dan anti-windup diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi masalah integral windup dan anti-windup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus masalah integral windup dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada masalah integral windup dan anti-windup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data masalah integral windup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang masalah integral windup dan anti-windup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait masalah integral windup dan anti-windup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian masalah integral windup dan anti-windup dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan masalah integral windup dan anti-windup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian masalah integral windup dan anti-windup dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan masalah integral windup dan anti-windup pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil masalah integral windup dan anti-windup sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada masalah integral windup dan anti-windup rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait masalah integral windup dan anti-windup. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan masalah integral windup dan anti-windup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian teknik analisis terkait masalah integral windup dan anti-windup. Pada akhir subbab, pembaca sanggup membedakan masalah integral windup dari anti-windup dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait masalah integral windup dan anti-windup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan masalah integral windup dalam teknik analisis terkait masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada kasus nyata pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah masalah integral windup dan anti-windup, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (masalah integral windup; anti-windup) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait masalah integral windup dan anti-windup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks masalah integral windup dan anti-windup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada masalah integral windup dan anti-windup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait masalah integral windup dan anti-windup yang memuat masalah integral windup: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada masalah integral windup dan anti-windup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada masalah integral windup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada masalah integral windup dan anti-windup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait masalah integral windup dan anti-windup. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar masalah integral windup dan anti-windup") dan subbab berikutnya ("Salah tafsir yang lazim mengenai masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar masalah integral windup dan anti-windup" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada masalah integral windup dan anti-windup ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian teknik analisis terkait masalah integral windup dan anti-windup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok masalah integral windup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai masalah integral windup dalam teknik analisis terkait masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah masalah integral windup dan anti-windup, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — masalah integral windup; anti-windup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait masalah integral windup dan anti-windup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks masalah integral windup dan anti-windup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada masalah integral windup dan anti-windup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait masalah integral windup dan anti-windup yang memuat masalah integral windup: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada masalah integral windup dan anti-windup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada masalah integral windup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada masalah integral windup dan anti-windup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait masalah integral windup dan anti-windup. Ruang subbab sebelumnya ("Penerapan masalah integral windup dan anti-windup pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan masalah integral windup dan anti-windup pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada masalah integral windup dan anti-windup ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian teknik analisis terkait masalah integral windup dan anti-windup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil masalah integral windup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait masalah integral windup dalam teknik analisis terkait masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah integral windup dan anti-windup dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (masalah integral windup; anti-windup) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait masalah integral windup dan anti-windup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah integral windup dan anti-windup bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah integral windup dan anti-windup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait masalah integral windup dan anti-windup diambil kasus yang memuat masalah integral windup, lalu masalah integral windup dan anti-windup dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah integral windup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah integral windup dan anti-windup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait masalah integral windup dan anti-windup. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai masalah integral windup dan anti-windup") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai masalah integral windup dan anti-windup" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait masalah integral windup dan anti-windup dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian teknik analisis terkait masalah integral windup dan anti-windup. Pada akhir subbab, pembaca sanggup membedakan masalah integral windup dari anti-windup dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait masalah integral windup dan anti-windup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam masalah integral windup dalam teknik analisis terkait masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah integral windup dan anti-windup dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — masalah integral windup; anti-windup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait masalah integral windup dan anti-windup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah integral windup dan anti-windup bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah integral windup dan anti-windup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait masalah integral windup dan anti-windup diambil kasus yang memuat masalah integral windup, lalu masalah integral windup dan anti-windup dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah integral windup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah integral windup dan anti-windup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait masalah integral windup dan anti-windup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait masalah integral windup dan anti-windup") dan subbab berikutnya ("Sintesis sementara mengenai masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait masalah integral windup dan anti-windup" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai masalah integral windup dan anti-windup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait masalah integral windup dan anti-windup dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai masalah integral windup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah integral windup dan anti-windup secara tepat dalam rangkaian teknik analisis terkait masalah integral windup dan anti-windup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai masalah integral windup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai masalah integral windup dalam teknik analisis terkait masalah integral windup dan anti-windup</li>
    <li>Pokok anti-windup pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah integral windup dan anti-windup dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — masalah integral windup; anti-windup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait masalah integral windup dan anti-windup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah integral windup dan anti-windup bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah integral windup dan anti-windup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait masalah integral windup dan anti-windup diambil kasus yang memuat masalah integral windup, lalu masalah integral windup dan anti-windup dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah integral windup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah integral windup dan anti-windup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait masalah integral windup dan anti-windup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam masalah integral windup dan anti-windup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam masalah integral windup dan anti-windup" sebagai bekal masuk; tanpa bekal itu, masalah integral windup dan anti-windup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait masalah integral windup dan anti-windup untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang derivative kick dan filter derivative". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait masalah integral windup dan anti-windup dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Batas keabsahan uraian tentang derivative kick dan filter derivative</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar derivative kick dan filter derivative; Batas keabsahan dan kegagalan model derivative kick dan filter derivative; Salah tafsir yang lazim mengenai derivative kick dan filter derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang derivative kick dan filter derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian batas keabsahan uraian tentang derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian derivative kick dalam batas keabsahan uraian tentang derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derivative kick dan filter derivative, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derivative kick dan filter derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derivative kick dan filter derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang derivative kick dan filter derivative yang memuat derivative kick: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada derivative kick dan filter derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derivative kick diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derivative kick dan filter derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang derivative kick dan filter derivative. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, derivative kick dan filter derivative meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang derivative kick dan filter derivative. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian batas keabsahan uraian tentang derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang derivative kick dan filter derivative</li>
    <li>Pokok hubungan dasar derivative kick pada subbab ini</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang derivative kick dan filter derivative. Ruang subbab sebelumnya ("Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada derivative kick dan filter derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang derivative kick dan filter derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian batas keabsahan uraian tentang derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang derivative kick dan filter derivative</li>
    <li>Pokok kegagalan model derivative kick pada subbab ini</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derivative kick dan filter derivative, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derivative kick dan filter derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derivative kick dan filter derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang derivative kick dan filter derivative yang memuat derivative kick: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada derivative kick dan filter derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derivative kick diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derivative kick dan filter derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang derivative kick dan filter derivative. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") dan subbab berikutnya ("Salah tafsir yang lazim mengenai derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian batas keabsahan uraian tentang derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai derivative kick dalam batas keabsahan uraian tentang derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derivative kick dan filter derivative, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derivative kick dan filter derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derivative kick dan filter derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang derivative kick dan filter derivative yang memuat derivative kick: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada derivative kick dan filter derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derivative kick diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derivative kick dan filter derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang derivative kick dan filter derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model derivative kick dan filter derivative") dan subbab berikutnya ("Pertanyaan terbuka terkait derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada derivative kick dan filter derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian batas keabsahan uraian tentang derivative kick dan filter derivative. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai derivative kick — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait derivative kick dalam batas keabsahan uraian tentang derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derivative kick dan filter derivative, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derivative kick dan filter derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derivative kick dan filter derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang derivative kick dan filter derivative yang memuat derivative kick: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada derivative kick dan filter derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derivative kick diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derivative kick dan filter derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang derivative kick dan filter derivative. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai derivative kick dan filter derivative") dan subbab berikutnya ("Sintesis sementara mengenai derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian batas keabsahan uraian tentang derivative kick dan filter derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil derivative kick dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai derivative kick dalam batas keabsahan uraian tentang derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang derivative kick dan filter derivative. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang derivative kick dan filter derivative untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar struktur industrial (series/parallel)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang derivative kick dan filter derivative dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar struktur industrial (series/parallel)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian struktur industrial (series/parallel) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar struktur industrial (series/parallel); Mekanisme struktur industrial (series/parallel) langkah demi langkah; Pertanyaan terbuka terkait struktur industrial (series/parallel). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar struktur industrial (series/parallel) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian struktur industrial (series/parallel) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian pertanyaan terbuka seputar struktur industrial (series/parallel). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok struktur industrial (series/parallel) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian struktur industrial (series/parallel) dalam pertanyaan terbuka seputar struktur industrial (series/parallel)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah struktur industrial (series/parallel), dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (struktur industrial (series/parallel)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar struktur industrial (series/parallel) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks struktur industrial (series/parallel).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada struktur industrial (series/parallel), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar struktur industrial (series/parallel) yang memuat struktur industrial (series/parallel): diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada struktur industrial (series/parallel) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada struktur industrial (series/parallel) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada struktur industrial (series/parallel), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar struktur industrial (series/parallel)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, struktur industrial (series/parallel) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar struktur industrial (series/parallel). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar struktur industrial (series/parallel)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar struktur industrial (series/parallel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian pertanyaan terbuka seputar struktur industrial (series/parallel). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok struktur industrial (series/parallel) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar struktur industrial (series/parallel)</li>
    <li>Pokok hubungan dasar struktur industrial (series/parallel) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti struktur industrial (series/parallel) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (struktur industrial (series/parallel)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar struktur industrial (series/parallel) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur struktur industrial (series/parallel) diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi struktur industrial (series/parallel) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus struktur industrial (series/parallel) dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada struktur industrial (series/parallel), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data struktur industrial (series/parallel) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang struktur industrial (series/parallel) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Ruang subbab sebelumnya ("Pengertian struktur industrial (series/parallel) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme struktur industrial (series/parallel) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian struktur industrial (series/parallel) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme struktur industrial (series/parallel) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil struktur industrial (series/parallel) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada struktur industrial (series/parallel) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme struktur industrial (series/parallel) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian pertanyaan terbuka seputar struktur industrial (series/parallel). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil struktur industrial (series/parallel) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme struktur industrial (series/parallel) langkah demi langkah dalam pertanyaan terbuka seputar struktur industrial (series/parallel)</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti struktur industrial (series/parallel) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — struktur industrial (series/parallel) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur struktur industrial (series/parallel) diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi struktur industrial (series/parallel) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus struktur industrial (series/parallel) dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada struktur industrial (series/parallel), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data struktur industrial (series/parallel) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang struktur industrial (series/parallel) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar struktur industrial (series/parallel)") dan subbab berikutnya ("Pertanyaan terbuka terkait struktur industrial (series/parallel)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar struktur industrial (series/parallel)" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait struktur industrial (series/parallel)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil struktur industrial (series/parallel) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada struktur industrial (series/parallel) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait struktur industrial (series/parallel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian pertanyaan terbuka seputar struktur industrial (series/parallel). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai struktur industrial (series/parallel) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait struktur industrial (series/parallel) dalam pertanyaan terbuka seputar struktur industrial (series/parallel)</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti struktur industrial (series/parallel) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — struktur industrial (series/parallel) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar struktur industrial (series/parallel), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur struktur industrial (series/parallel) diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi struktur industrial (series/parallel) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus struktur industrial (series/parallel) dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada struktur industrial (series/parallel), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data struktur industrial (series/parallel) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang struktur industrial (series/parallel) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Ruang subbab sebelumnya ("Mekanisme struktur industrial (series/parallel) langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam struktur industrial (series/parallel)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme struktur industrial (series/parallel) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam struktur industrial (series/parallel)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil struktur industrial (series/parallel) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam struktur industrial (series/parallel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian pertanyaan terbuka seputar struktur industrial (series/parallel). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil struktur industrial (series/parallel) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam struktur industrial (series/parallel) dalam pertanyaan terbuka seputar struktur industrial (series/parallel)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: struktur industrial (series/parallel) dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — struktur industrial (series/parallel) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada struktur industrial (series/parallel) bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal struktur industrial (series/parallel) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar struktur industrial (series/parallel) diambil kasus yang memuat struktur industrial (series/parallel), lalu struktur industrial (series/parallel) dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data struktur industrial (series/parallel) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga struktur industrial (series/parallel) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar struktur industrial (series/parallel) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait struktur industrial (series/parallel)") dan subbab berikutnya ("Sintesis sementara mengenai struktur industrial (series/parallel)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait struktur industrial (series/parallel)" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai struktur industrial (series/parallel)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar struktur industrial (series/parallel) dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai struktur industrial (series/parallel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan struktur industrial (series/parallel) secara tepat dalam rangkaian pertanyaan terbuka seputar struktur industrial (series/parallel). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai struktur industrial (series/parallel) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai struktur industrial (series/parallel) dalam pertanyaan terbuka seputar struktur industrial (series/parallel)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah struktur industrial (series/parallel), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — struktur industrial (series/parallel) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks struktur industrial (series/parallel).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada struktur industrial (series/parallel), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar struktur industrial (series/parallel) yang memuat struktur industrial (series/parallel): diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada struktur industrial (series/parallel) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada struktur industrial (series/parallel) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada struktur industrial (series/parallel), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar struktur industrial (series/parallel). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam struktur industrial (series/parallel)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam struktur industrial (series/parallel)" sebagai bekal masuk; tanpa bekal itu, struktur industrial (series/parallel) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar struktur industrial (series/parallel) untuk dipakai pada bab berikutnya, "Pendalaman: derivative kick dan filter derivative". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pendalaman: derivative kick dan filter derivative</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar derivative kick dan filter derivative; Penerapan derivative kick dan filter derivative pada kasus nyata; Batas keabsahan dan kegagalan model derivative kick dan filter derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: derivative kick dan filter derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian pendalaman: derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian derivative kick dalam pendalaman: derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: derivative kick dan filter derivative. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, derivative kick dan filter derivative meletakkan bekal bagi seluruh rangkaian pendalaman: derivative kick dan filter derivative. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: derivative kick dan filter derivative dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian pendalaman: derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: derivative kick dan filter derivative</li>
    <li>Pokok hubungan dasar derivative kick pada subbab ini</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: derivative kick dan filter derivative. Ruang subbab sebelumnya ("Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan derivative kick dan filter derivative pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan derivative kick dan filter derivative pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada derivative kick dan filter derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: derivative kick dan filter derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan derivative kick dan filter derivative pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian pendalaman: derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan derivative kick dalam pendalaman: derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derivative kick dan filter derivative, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada pendalaman: derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derivative kick dan filter derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derivative kick dan filter derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: derivative kick dan filter derivative yang memuat derivative kick: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada derivative kick dan filter derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derivative kick diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derivative kick dan filter derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: derivative kick dan filter derivative. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") dan subbab berikutnya ("Batas keabsahan dan kegagalan model derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada derivative kick dan filter derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian pendalaman: derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: derivative kick dan filter derivative</li>
    <li>Pokok kegagalan model derivative kick pada subbab ini</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: derivative kick dan filter derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan derivative kick dan filter derivative pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan derivative kick dan filter derivative pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: derivative kick dan filter derivative dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian pendalaman: derivative kick dan filter derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil derivative kick dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai derivative kick dalam pendalaman: derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada pendalaman: derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: derivative kick dan filter derivative. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model derivative kick dan filter derivative") dan subbab berikutnya ("Sintesis sementara mengenai derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada derivative kick dan filter derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: derivative kick dan filter derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian pendalaman: derivative kick dan filter derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok derivative kick tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai derivative kick dalam pendalaman: derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: derivative kick dan filter derivative. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: derivative kick dan filter derivative untuk dipakai pada bab berikutnya, "Mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian PID dua-derajat kebebasan (2-DOF) pengantar dan kedudukannya dalam bab ini; Penerapan PID dua-derajat kebebasan (2-DOF) pengantar pada kasus nyata; Batas keabsahan dan kegagalan model PID dua-derajat kebebasan (2-DOF) pengantar; Teknik pengukuran yang terkait dengan PID dua-derajat kebebasan (2-DOF) pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID dua-derajat kebebasan (2-DOF) pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID dua-derajat kebebasan (2-DOF) pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID dua-derajat kebebasan (2-DOF) pengantar dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID dua-derajat kebebasan (2-DOF) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (PID dua-derajat kebebasan (2-DOF) pengantar) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID dua-derajat kebebasan (2-DOF) pengantar diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID dua-derajat kebebasan (2-DOF) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID dua-derajat kebebasan (2-DOF) pengantar dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada PID dua-derajat kebebasan (2-DOF) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID dua-derajat kebebasan (2-DOF) pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID dua-derajat kebebasan (2-DOF) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan PID dua-derajat kebebasan (2-DOF) pengantar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID dua-derajat kebebasan (2-DOF) pengantar meletakkan bekal bagi seluruh rangkaian mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Ke depan, hasilnya diteruskan ke "Penerapan PID dua-derajat kebebasan (2-DOF) pengantar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID dua-derajat kebebasan (2-DOF) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan PID dua-derajat kebebasan (2-DOF) pengantar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID dua-derajat kebebasan (2-DOF) pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PID dua-derajat kebebasan (2-DOF) pengantar pada kasus nyata dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID dua-derajat kebebasan (2-DOF) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (PID dua-derajat kebebasan (2-DOF) pengantar) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID dua-derajat kebebasan (2-DOF) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID dua-derajat kebebasan (2-DOF) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar yang memuat PID dua-derajat kebebasan (2-DOF) pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada PID dua-derajat kebebasan (2-DOF) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID dua-derajat kebebasan (2-DOF) pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID dua-derajat kebebasan (2-DOF) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Ruang subbab sebelumnya ("Pengertian PID dua-derajat kebebasan (2-DOF) pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID dua-derajat kebebasan (2-DOF) pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PID dua-derajat kebebasan (2-DOF) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PID dua-derajat kebebasan (2-DOF) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PID dua-derajat kebebasan (2-DOF) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Pada akhir subbab, pembaca sanggup membedakan PID dua-derajat kebebasan (2-DOF) pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Pokok kegagalan model PID dua-derajat kebebasan (2-DOF) pengantar pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID dua-derajat kebebasan (2-DOF) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — PID dua-derajat kebebasan (2-DOF) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID dua-derajat kebebasan (2-DOF) pengantar bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID dua-derajat kebebasan (2-DOF) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar diambil kasus yang memuat PID dua-derajat kebebasan (2-DOF) pengantar, lalu PID dua-derajat kebebasan (2-DOF) pengantar dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID dua-derajat kebebasan (2-DOF) pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID dua-derajat kebebasan (2-DOF) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan PID dua-derajat kebebasan (2-DOF) pengantar pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PID dua-derajat kebebasan (2-DOF) pengantar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PID dua-derajat kebebasan (2-DOF) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PID dua-derajat kebebasan (2-DOF) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Pada akhir subbab, pembaca sanggup membedakan PID dua-derajat kebebasan (2-DOF) pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PID dua-derajat kebebasan (2-DOF) pengantar dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID dua-derajat kebebasan (2-DOF) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — PID dua-derajat kebebasan (2-DOF) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID dua-derajat kebebasan (2-DOF) pengantar diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID dua-derajat kebebasan (2-DOF) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID dua-derajat kebebasan (2-DOF) pengantar dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada PID dua-derajat kebebasan (2-DOF) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID dua-derajat kebebasan (2-DOF) pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID dua-derajat kebebasan (2-DOF) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PID dua-derajat kebebasan (2-DOF) pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PID dua-derajat kebebasan (2-DOF) pengantar" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PID dua-derajat kebebasan (2-DOF) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID dua-derajat kebebasan (2-DOF) pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID dua-derajat kebebasan (2-DOF) pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PID dua-derajat kebebasan (2-DOF) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID dua-derajat kebebasan (2-DOF) pengantar secara tepat dalam rangkaian mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID dua-derajat kebebasan (2-DOF) pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PID dua-derajat kebebasan (2-DOF) pengantar dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID dua-derajat kebebasan (2-DOF) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (PID dua-derajat kebebasan (2-DOF) pengantar) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID dua-derajat kebebasan (2-DOF) pengantar diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID dua-derajat kebebasan (2-DOF) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID dua-derajat kebebasan (2-DOF) pengantar dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada PID dua-derajat kebebasan (2-DOF) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID dua-derajat kebebasan (2-DOF) pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID dua-derajat kebebasan (2-DOF) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PID dua-derajat kebebasan (2-DOF) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PID dua-derajat kebebasan (2-DOF) pengantar" sebagai bekal masuk; tanpa bekal itu, PID dua-derajat kebebasan (2-DOF) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik PID dua-derajat kebebasan (2-DOF) pengantar untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID dua-derajat kebebasan (2-DOF) pengantar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar efek terhadap rise time, overshoot, steady-state error; Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah; Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error; Batas keabsahan dan kegagalan model efek terhadap rise time, overshoot, steady-state error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar efek terhadap rise time, overshoot, steady-state error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil efek terhadap rise time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok hubungan dasar efek terhadap rise time pada subbab ini</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek terhadap rise time, overshoot, steady-state error dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (efek terhadap rise time; overshoot; steady-state error) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek terhadap rise time, overshoot, steady-state error bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek terhadap rise time, overshoot, steady-state error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error diambil kasus yang memuat efek terhadap rise time, lalu efek terhadap rise time, overshoot, steady-state error dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek terhadap rise time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek terhadap rise time, overshoot, steady-state error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, efek terhadap rise time, overshoot, steady-state error meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Ke depan, hasilnya diteruskan ke "Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada efek terhadap rise time, overshoot, steady-state error, kekeliruan khas pembaca adalah tertukar antara efek terhadap rise time dan overshoot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai efek terhadap rise time — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme efek terhadap rise time dalam perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Pokok steady-state error langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti efek terhadap rise time, overshoot, steady-state error sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (efek terhadap rise time; overshoot; steady-state error) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur efek terhadap rise time, overshoot, steady-state error diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi efek terhadap rise time, overshoot, steady-state error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus efek terhadap rise time dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada efek terhadap rise time, overshoot, steady-state error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data efek terhadap rise time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang efek terhadap rise time, overshoot, steady-state error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar efek terhadap rise time, overshoot, steady-state error") dan subbab berikutnya ("Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar efek terhadap rise time, overshoot, steady-state error" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil efek terhadap rise time, overshoot, steady-state error sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada efek terhadap rise time, overshoot, steady-state error rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok efek terhadap rise time tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung efek terhadap rise time pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek terhadap rise time, overshoot, steady-state error dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — efek terhadap rise time; overshoot; steady-state error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek terhadap rise time, overshoot, steady-state error bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek terhadap rise time, overshoot, steady-state error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error diambil kasus yang memuat efek terhadap rise time, lalu efek terhadap rise time, overshoot, steady-state error dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek terhadap rise time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek terhadap rise time, overshoot, steady-state error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Ruang subbab sebelumnya ("Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model efek terhadap rise time, overshoot, steady-state error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model efek terhadap rise time, overshoot, steady-state error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok efek terhadap rise time tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok kegagalan model efek terhadap rise time pada subbab ini</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah efek terhadap rise time, overshoot, steady-state error, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — efek terhadap rise time; overshoot; steady-state error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks efek terhadap rise time, overshoot, steady-state error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada efek terhadap rise time, overshoot, steady-state error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error yang memuat efek terhadap rise time: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada efek terhadap rise time, overshoot, steady-state error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada efek terhadap rise time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada efek terhadap rise time, overshoot, steady-state error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error") dan subbab berikutnya ("Sintesis sementara mengenai efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai efek terhadap rise time, overshoot, steady-state error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai efek terhadap rise time, overshoot, steady-state error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil efek terhadap rise time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai efek terhadap rise time dalam perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Pokok steady-state error pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek terhadap rise time, overshoot, steady-state error dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (efek terhadap rise time; overshoot; steady-state error) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek terhadap rise time, overshoot, steady-state error bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek terhadap rise time, overshoot, steady-state error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error diambil kasus yang memuat efek terhadap rise time, lalu efek terhadap rise time, overshoot, steady-state error dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek terhadap rise time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek terhadap rise time, overshoot, steady-state error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model efek terhadap rise time, overshoot, steady-state error" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error untuk dipakai pada bab berikutnya, "Studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami efek terhadap rise time, overshoot, steady-state error dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar aksi kontrol P, I, D dan kombinasi PI, PD, PID; Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah; Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID; Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aksi kontrol P — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata</li>
    <li>Pokok hubungan dasar aksi kontrol P pada subbab ini</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Ruang subbab berikutnya ("Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aksi kontrol P, I, D dan kombinasi PI, PD, PID meletakkan bekal bagi seluruh rangkaian studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, kekeliruan khas pembaca adalah tertukar antara aksi kontrol P dan kombinasi PI, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aksi kontrol P tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aksi kontrol P dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Pokok PID langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (aksi kontrol P; kombinasi PI) diurai lebih dulu, sebab kekeliruan pada studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aksi kontrol P, I, D dan kombinasi PI, PD, PID ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aksi kontrol P dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aksi kontrol P pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (aksi kontrol P; kombinasi PI) diurai lebih dulu, sebab kekeliruan pada studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aksi kontrol P dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aksi kontrol P, I, D dan kombinasi PI, PD, PID diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aksi kontrol P, I, D dan kombinasi PI, PD, PID pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aksi kontrol P dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aksi kontrol P yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Sintesis sementara mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aksi kontrol P, I, D dan kombinasi PI, PD, PID rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aksi kontrol P dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aksi kontrol P, I, D dan kombinasi PI, PD, PID pada sistem nyata untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar kriteria kualitas loop industri (IAE/ITAE sekilas); Bukti, data, dan contoh pendukung kriteria kualitas loop industri (IAE/ITAE sekilas); Batas keabsahan dan kegagalan model kriteria kualitas loop industri (IAE/ITAE sekilas); Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Pokok hubungan dasar kriteria kualitas loop industri (IAE/ITAE sekilas) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kualitas loop industri (IAE/ITAE sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kualitas loop industri (IAE/ITAE sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada kriteria kualitas loop industri (IAE/ITAE sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kualitas loop industri (IAE/ITAE sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kriteria kualitas loop industri (IAE/ITAE sekilas) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kriteria kualitas loop industri (IAE/ITAE sekilas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kualitas loop industri (IAE/ITAE sekilas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kriteria kualitas loop industri (IAE/ITAE sekilas) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria kualitas loop industri (IAE/ITAE sekilas) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria kualitas loop industri (IAE/ITAE sekilas) bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria kualitas loop industri (IAE/ITAE sekilas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) diambil kasus yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas), lalu kriteria kualitas loop industri (IAE/ITAE sekilas) dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria kualitas loop industri (IAE/ITAE sekilas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria kualitas loop industri (IAE/ITAE sekilas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kriteria kualitas loop industri (IAE/ITAE sekilas)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Pada akhir subbab, pembaca sanggup membedakan kriteria kualitas loop industri (IAE/ITAE sekilas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Pokok kegagalan model kriteria kualitas loop industri (IAE/ITAE sekilas) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kualitas loop industri (IAE/ITAE sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kriteria kualitas loop industri (IAE/ITAE sekilas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kualitas loop industri (IAE/ITAE sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada kriteria kualitas loop industri (IAE/ITAE sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kualitas loop industri (IAE/ITAE sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kriteria kualitas loop industri (IAE/ITAE sekilas)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kualitas loop industri (IAE/ITAE sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kualitas loop industri (IAE/ITAE sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada kriteria kualitas loop industri (IAE/ITAE sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kualitas loop industri (IAE/ITAE sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kriteria kualitas loop industri (IAE/ITAE sekilas)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kriteria kualitas loop industri (IAE/ITAE sekilas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kriteria kualitas loop industri (IAE/ITAE sekilas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas) dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kualitas loop industri (IAE/ITAE sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kualitas loop industri (IAE/ITAE sekilas) diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kualitas loop industri (IAE/ITAE sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kualitas loop industri (IAE/ITAE sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada kriteria kualitas loop industri (IAE/ITAE sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kualitas loop industri (IAE/ITAE sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)") dan subbab berikutnya ("Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kualitas loop industri (IAE/ITAE sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kualitas loop industri (IAE/ITAE sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kualitas loop industri (IAE/ITAE sekilas) diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kualitas loop industri (IAE/ITAE sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kualitas loop industri (IAE/ITAE sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada kriteria kualitas loop industri (IAE/ITAE sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kualitas loop industri (IAE/ITAE sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada kriteria kualitas loop industri (IAE/ITAE sekilas) untuk dipakai pada bab berikutnya, "Aksi kontrol P, I, D dan kombinasi PI, PD, PID". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aksi kontrol P, I, D dan kombinasi PI, PD, PID</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian aksi kontrol P, I, D dan kombinasi PI, PD, PID dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID; Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID; Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aksi kontrol P, I, D dan kombinasi PI, PD, PID dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aksi kontrol P dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aksi kontrol P dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — aksi kontrol P; kombinasi PI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aksi kontrol P, I, D dan kombinasi PI, PD, PID, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aksi kontrol P, I, D dan kombinasi PI, PD, PID meletakkan bekal bagi seluruh rangkaian aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian aksi kontrol P, I, D dan kombinasi PI, PD, PID. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aksi kontrol P — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aksi kontrol P pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — aksi kontrol P; kombinasi PI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aksi kontrol P, I, D dan kombinasi PI, PD, PID, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aksi kontrol P, I, D dan kombinasi PI, PD, PID diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Pengertian aksi kontrol P, I, D dan kombinasi PI, PD, PID dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aksi kontrol P, I, D dan kombinasi PI, PD, PID dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kegagalan model aksi kontrol P pada subbab ini</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aksi kontrol P, I, D dan kombinasi PI, PD, PID diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian aksi kontrol P, I, D dan kombinasi PI, PD, PID. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aksi kontrol P tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aksi kontrol P dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (aksi kontrol P; kombinasi PI) diurai lebih dulu, sebab kekeliruan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aksi kontrol P, I, D dan kombinasi PI, PD, PID diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aksi kontrol P, I, D dan kombinasi PI, PD, PID pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aksi kontrol P dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aksi kontrol P yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aksi kontrol P, I, D dan kombinasi PI, PD, PID rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian aksi kontrol P, I, D dan kombinasi PI, PD, PID. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aksi kontrol P tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aksi kontrol P dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aksi kontrol P, I, D dan kombinasi PI, PD, PID untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian efek terhadap rise time, overshoot, steady-state error dan kedudukannya dalam bab ini; Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah; Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error; Penerapan efek terhadap rise time, overshoot, steady-state error pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian efek terhadap rise time, overshoot, steady-state error dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Pada akhir subbab, pembaca sanggup membedakan efek terhadap rise time dari overshoot dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian efek terhadap rise time dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Pokok steady-state error pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah efek terhadap rise time, overshoot, steady-state error, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (efek terhadap rise time; overshoot; steady-state error) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks efek terhadap rise time, overshoot, steady-state error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada efek terhadap rise time, overshoot, steady-state error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error yang memuat efek terhadap rise time: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada efek terhadap rise time, overshoot, steady-state error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada efek terhadap rise time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada efek terhadap rise time, overshoot, steady-state error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Ruang subbab berikutnya ("Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, efek terhadap rise time, overshoot, steady-state error meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Ke depan, hasilnya diteruskan ke "Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil efek terhadap rise time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme efek terhadap rise time dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Pokok steady-state error langkah demi langkah pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek terhadap rise time, overshoot, steady-state error dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (efek terhadap rise time; overshoot; steady-state error) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek terhadap rise time, overshoot, steady-state error bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek terhadap rise time, overshoot, steady-state error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error diambil kasus yang memuat efek terhadap rise time, lalu efek terhadap rise time, overshoot, steady-state error dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek terhadap rise time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek terhadap rise time, overshoot, steady-state error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian efek terhadap rise time, overshoot, steady-state error dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian efek terhadap rise time, overshoot, steady-state error dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada efek terhadap rise time, overshoot, steady-state error, kekeliruan khas pembaca adalah tertukar antara efek terhadap rise time dan overshoot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil efek terhadap rise time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung efek terhadap rise time pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah efek terhadap rise time, overshoot, steady-state error, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — efek terhadap rise time; overshoot; steady-state error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks efek terhadap rise time, overshoot, steady-state error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada efek terhadap rise time, overshoot, steady-state error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error yang memuat efek terhadap rise time: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada efek terhadap rise time, overshoot, steady-state error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada efek terhadap rise time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada efek terhadap rise time, overshoot, steady-state error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Ruang subbab sebelumnya ("Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah") dan subbab berikutnya ("Penerapan efek terhadap rise time, overshoot, steady-state error pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme efek terhadap rise time, overshoot, steady-state error langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan efek terhadap rise time, overshoot, steady-state error pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan efek terhadap rise time, overshoot, steady-state error pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil efek terhadap rise time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan efek terhadap rise time dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Pokok steady-state error pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti efek terhadap rise time, overshoot, steady-state error sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — efek terhadap rise time; overshoot; steady-state error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur efek terhadap rise time, overshoot, steady-state error diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi efek terhadap rise time, overshoot, steady-state error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus efek terhadap rise time dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada efek terhadap rise time, overshoot, steady-state error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data efek terhadap rise time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang efek terhadap rise time, overshoot, steady-state error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung efek terhadap rise time, overshoot, steady-state error" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan efek terhadap rise time, overshoot, steady-state error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil efek terhadap rise time, overshoot, steady-state error sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada efek terhadap rise time, overshoot, steady-state error rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan efek terhadap rise time, overshoot, steady-state error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil efek terhadap rise time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan efek terhadap rise time dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Pokok steady-state error pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: efek terhadap rise time, overshoot, steady-state error dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (efek terhadap rise time; overshoot; steady-state error) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada efek terhadap rise time, overshoot, steady-state error bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal efek terhadap rise time, overshoot, steady-state error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error diambil kasus yang memuat efek terhadap rise time, lalu efek terhadap rise time, overshoot, steady-state error dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data efek terhadap rise time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga efek terhadap rise time, overshoot, steady-state error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan efek terhadap rise time, overshoot, steady-state error pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan efek terhadap rise time, overshoot, steady-state error pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam efek terhadap rise time, overshoot, steady-state error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada efek terhadap rise time, overshoot, steady-state error, kekeliruan khas pembaca adalah tertukar antara efek terhadap rise time dan overshoot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam efek terhadap rise time, overshoot, steady-state error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Pada akhir subbab, pembaca sanggup membedakan efek terhadap rise time dari overshoot dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam efek terhadap rise time dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Pokok steady-state error pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti efek terhadap rise time, overshoot, steady-state error sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (efek terhadap rise time; overshoot; steady-state error) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur efek terhadap rise time, overshoot, steady-state error diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi efek terhadap rise time, overshoot, steady-state error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus efek terhadap rise time dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada efek terhadap rise time, overshoot, steady-state error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data efek terhadap rise time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang efek terhadap rise time, overshoot, steady-state error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan efek terhadap rise time, overshoot, steady-state error") dan subbab berikutnya ("Sintesis sementara mengenai efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan efek terhadap rise time, overshoot, steady-state error" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai efek terhadap rise time, overshoot, steady-state error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil efek terhadap rise time, overshoot, steady-state error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai efek terhadap rise time, overshoot, steady-state error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan efek terhadap rise time, overshoot, steady-state error secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil efek terhadap rise time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai efek terhadap rise time dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error</li>
    <li>Pokok overshoot pada subbab ini</li>
    <li>Pokok steady-state error pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti efek terhadap rise time, overshoot, steady-state error sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — efek terhadap rise time; overshoot; steady-state error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur efek terhadap rise time, overshoot, steady-state error diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi efek terhadap rise time, overshoot, steady-state error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus efek terhadap rise time dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada efek terhadap rise time, overshoot, steady-state error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data efek terhadap rise time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang efek terhadap rise time, overshoot, steady-state error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam efek terhadap rise time, overshoot, steady-state error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam efek terhadap rise time, overshoot, steady-state error" sebagai bekal masuk; tanpa bekal itu, efek terhadap rise time, overshoot, steady-state error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada efek terhadap rise time, overshoot, steady-state error untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang penalaan lapangan dan bump test". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil efek terhadap rise time, overshoot, steady-state error sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang penalaan lapangan dan bump test</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian penalaan lapangan dan bump test dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar penalaan lapangan dan bump test; Mekanisme penalaan lapangan dan bump test langkah demi langkah; Penerapan penalaan lapangan dan bump test pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang penalaan lapangan dan bump test sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian penalaan lapangan dan bump test dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan lapangan dan bump test secara tepat dalam rangkaian salah tafsir yang lazim tentang penalaan lapangan dan bump test. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penalaan lapangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian penalaan lapangan dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test</li>
    <li>Pokok bump test pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penalaan lapangan dan bump test dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — penalaan lapangan; bump test — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang penalaan lapangan dan bump test, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penalaan lapangan dan bump test bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penalaan lapangan dan bump test dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang penalaan lapangan dan bump test diambil kasus yang memuat penalaan lapangan, lalu penalaan lapangan dan bump test dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penalaan lapangan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penalaan lapangan dan bump test harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar penalaan lapangan dan bump test") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penalaan lapangan dan bump test meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang penalaan lapangan dan bump test. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar penalaan lapangan dan bump test", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang penalaan lapangan dan bump test dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar penalaan lapangan dan bump test</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan lapangan dan bump test secara tepat dalam rangkaian salah tafsir yang lazim tentang penalaan lapangan dan bump test. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penalaan lapangan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test</li>
    <li>Pokok hubungan dasar penalaan lapangan pada subbab ini</li>
    <li>Pokok bump test pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penalaan lapangan dan bump test, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — penalaan lapangan; bump test — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penalaan lapangan dan bump test.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penalaan lapangan dan bump test, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang penalaan lapangan dan bump test yang memuat penalaan lapangan: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada penalaan lapangan dan bump test baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penalaan lapangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penalaan lapangan dan bump test, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Ruang subbab sebelumnya ("Pengertian penalaan lapangan dan bump test dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme penalaan lapangan dan bump test langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian penalaan lapangan dan bump test dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, penalaan lapangan dan bump test kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme penalaan lapangan dan bump test langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada penalaan lapangan dan bump test ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme penalaan lapangan dan bump test langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan lapangan dan bump test secara tepat dalam rangkaian salah tafsir yang lazim tentang penalaan lapangan dan bump test. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penalaan lapangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme penalaan lapangan dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test</li>
    <li>Pokok bump test langkah demi langkah pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penalaan lapangan dan bump test, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — penalaan lapangan; bump test — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang penalaan lapangan dan bump test, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penalaan lapangan dan bump test.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penalaan lapangan dan bump test, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang penalaan lapangan dan bump test yang memuat penalaan lapangan: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada penalaan lapangan dan bump test baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penalaan lapangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penalaan lapangan dan bump test, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang penalaan lapangan dan bump test dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penalaan lapangan dan bump test") dan subbab berikutnya ("Penerapan penalaan lapangan dan bump test pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar penalaan lapangan dan bump test" sebagai bekal masuk; tanpa bekal itu, penalaan lapangan dan bump test kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan penalaan lapangan dan bump test pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada penalaan lapangan dan bump test ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan penalaan lapangan dan bump test pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan lapangan dan bump test secara tepat dalam rangkaian salah tafsir yang lazim tentang penalaan lapangan dan bump test. Pada akhir subbab, pembaca sanggup membedakan penalaan lapangan dari bump test dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan penalaan lapangan dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test</li>
    <li>Pokok bump test pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penalaan lapangan dan bump test, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — penalaan lapangan; bump test — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang penalaan lapangan dan bump test, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penalaan lapangan dan bump test.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penalaan lapangan dan bump test, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang penalaan lapangan dan bump test yang memuat penalaan lapangan: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada penalaan lapangan dan bump test baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penalaan lapangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penalaan lapangan dan bump test, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Ruang subbab sebelumnya ("Mekanisme penalaan lapangan dan bump test langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai penalaan lapangan dan bump test") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme penalaan lapangan dan bump test langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, penalaan lapangan dan bump test kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai penalaan lapangan dan bump test", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada penalaan lapangan dan bump test ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai penalaan lapangan dan bump test</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan lapangan dan bump test secara tepat dalam rangkaian salah tafsir yang lazim tentang penalaan lapangan dan bump test. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penalaan lapangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai penalaan lapangan dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test</li>
    <li>Pokok bump test pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penalaan lapangan dan bump test, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — penalaan lapangan; bump test — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penalaan lapangan dan bump test.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penalaan lapangan dan bump test, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang penalaan lapangan dan bump test yang memuat penalaan lapangan: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada penalaan lapangan dan bump test baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penalaan lapangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penalaan lapangan dan bump test, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Ruang subbab sebelumnya ("Penerapan penalaan lapangan dan bump test pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang penalaan lapangan dan bump test") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan penalaan lapangan dan bump test pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, penalaan lapangan dan bump test kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang penalaan lapangan dan bump test", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada penalaan lapangan dan bump test ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PID menggabungkan koreksi kini, lampau, dan antisipasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang penalaan lapangan dan bump test</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan lapangan dan bump test secara tepat dalam rangkaian salah tafsir yang lazim tentang penalaan lapangan dan bump test. Pada akhir subbab, pembaca sanggup membedakan penalaan lapangan dari bump test dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang penalaan lapangan dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test</li>
    <li>Pokok bump test pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penalaan lapangan dan bump test sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (penalaan lapangan; bump test) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang penalaan lapangan dan bump test umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penalaan lapangan dan bump test diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penalaan lapangan dan bump test pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penalaan lapangan dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada penalaan lapangan dan bump test, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penalaan lapangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penalaan lapangan dan bump test dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai penalaan lapangan dan bump test") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan penalaan lapangan dan bump test") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai penalaan lapangan dan bump test" sebagai bekal masuk; tanpa bekal itu, penalaan lapangan dan bump test kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan penalaan lapangan dan bump test", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penalaan lapangan dan bump test sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan penalaan lapangan dan bump test</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan lapangan dan bump test secara tepat dalam rangkaian salah tafsir yang lazim tentang penalaan lapangan dan bump test. Pada akhir subbab, pembaca sanggup membedakan penalaan lapangan dari bump test dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan penalaan lapangan dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test</li>
    <li>Pokok bump test pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penalaan lapangan dan bump test dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — penalaan lapangan; bump test — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penalaan lapangan dan bump test bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penalaan lapangan dan bump test dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang penalaan lapangan dan bump test diambil kasus yang memuat penalaan lapangan, lalu penalaan lapangan dan bump test dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penalaan lapangan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penalaan lapangan dan bump test harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang penalaan lapangan dan bump test. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang penalaan lapangan dan bump test") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang penalaan lapangan dan bump test" sebagai bekal masuk; tanpa bekal itu, penalaan lapangan dan bump test kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang penalaan lapangan dan bump test untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan derivative kick dan filter derivative". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang penalaan lapangan dan bump test dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada penalaan lapangan dan bump test, kekeliruan khas pembaca adalah tertukar antara penalaan lapangan dan bump test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Contoh penerapan gagasan derivative kick dan filter derivative</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar derivative kick dan filter derivative; Bukti, data, dan contoh pendukung derivative kick dan filter derivative; Penerapan derivative kick dan filter derivative pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan derivative kick dan filter derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian contoh penerapan gagasan derivative kick dan filter derivative. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai derivative kick — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian derivative kick dalam contoh penerapan gagasan derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derivative kick dan filter derivative, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — derivative kick; filter derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan derivative kick dan filter derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derivative kick dan filter derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derivative kick dan filter derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan derivative kick dan filter derivative yang memuat derivative kick: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada derivative kick dan filter derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derivative kick diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derivative kick dan filter derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan derivative kick dan filter derivative. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, derivative kick dan filter derivative meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan derivative kick dan filter derivative. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian contoh penerapan gagasan derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan derivative kick dan filter derivative</li>
    <li>Pokok hubungan dasar derivative kick pada subbab ini</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: derivative kick dan filter derivative dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada derivative kick dan filter derivative bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal derivative kick dan filter derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan derivative kick dan filter derivative diambil kasus yang memuat derivative kick, lalu derivative kick dan filter derivative dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data derivative kick dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga derivative kick dan filter derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan derivative kick dan filter derivative. Ruang subbab sebelumnya ("Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian derivative kick dan filter derivative dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan derivative kick dan filter derivative dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada derivative kick dan filter derivative, kekeliruan khas pembaca adalah tertukar antara derivative kick dan filter derivative, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian contoh penerapan gagasan derivative kick dan filter derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil derivative kick dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan derivative kick dan filter derivative</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung derivative kick pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (derivative kick; filter derivative) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan derivative kick dan filter derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan derivative kick dan filter derivative. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar derivative kick dan filter derivative") dan subbab berikutnya ("Penerapan derivative kick dan filter derivative pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan derivative kick dan filter derivative pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan derivative kick dan filter derivative pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian contoh penerapan gagasan derivative kick dan filter derivative. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai derivative kick — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan derivative kick dalam contoh penerapan gagasan derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah derivative kick dan filter derivative, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks derivative kick dan filter derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada derivative kick dan filter derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan derivative kick dan filter derivative yang memuat derivative kick: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada derivative kick dan filter derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada derivative kick diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada derivative kick dan filter derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan derivative kick dan filter derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung derivative kick dan filter derivative") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan derivative kick dan filter derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung derivative kick dan filter derivative" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan derivative kick dan filter derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada derivative kick dan filter derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan derivative kick dan filter derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan derivative kick dan filter derivative secara tepat dalam rangkaian contoh penerapan gagasan derivative kick dan filter derivative. Pada akhir subbab, pembaca sanggup membedakan derivative kick dari filter derivative dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan derivative kick dan filter derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan derivative kick dalam contoh penerapan gagasan derivative kick dan filter derivative</li>
    <li>Pokok filter derivative pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti derivative kick dan filter derivative sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — derivative kick; filter derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan derivative kick dan filter derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur derivative kick dan filter derivative diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi derivative kick dan filter derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus derivative kick dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada derivative kick dan filter derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data derivative kick yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang derivative kick dan filter derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan derivative kick dan filter derivative. Ruang subbab sebelumnya ("Penerapan derivative kick dan filter derivative pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan derivative kick dan filter derivative pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, derivative kick dan filter derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan derivative kick dan filter derivative untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil derivative kick dan filter derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada derivative kick dan filter derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan derivative kick dan filter derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian kriteria kualitas loop industri (IAE/ITAE sekilas) dan kedudukannya dalam bab ini; Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah; Penerapan kriteria kualitas loop industri (IAE/ITAE sekilas) pada kasus nyata; Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kriteria kualitas loop industri (IAE/ITAE sekilas) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Pada akhir subbab, pembaca sanggup membedakan kriteria kualitas loop industri (IAE/ITAE sekilas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kriteria kualitas loop industri (IAE/ITAE sekilas) dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kualitas loop industri (IAE/ITAE sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kriteria kualitas loop industri (IAE/ITAE sekilas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kualitas loop industri (IAE/ITAE sekilas) diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kualitas loop industri (IAE/ITAE sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kualitas loop industri (IAE/ITAE sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada kriteria kualitas loop industri (IAE/ITAE sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kualitas loop industri (IAE/ITAE sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab berikutnya ("Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kriteria kualitas loop industri (IAE/ITAE sekilas) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Ke depan, hasilnya diteruskan ke "Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kualitas loop industri (IAE/ITAE sekilas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kualitas loop industri (IAE/ITAE sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kualitas loop industri (IAE/ITAE sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kualitas loop industri (IAE/ITAE sekilas) diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kualitas loop industri (IAE/ITAE sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kualitas loop industri (IAE/ITAE sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada kriteria kualitas loop industri (IAE/ITAE sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kualitas loop industri (IAE/ITAE sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian kriteria kualitas loop industri (IAE/ITAE sekilas) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan kriteria kualitas loop industri (IAE/ITAE sekilas) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kriteria kualitas loop industri (IAE/ITAE sekilas) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kriteria kualitas loop industri (IAE/ITAE sekilas) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kriteria kualitas loop industri (IAE/ITAE sekilas) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kriteria kualitas loop industri (IAE/ITAE sekilas) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kualitas loop industri (IAE/ITAE sekilas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kriteria kualitas loop industri (IAE/ITAE sekilas) pada kasus nyata dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kualitas loop industri (IAE/ITAE sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kualitas loop industri (IAE/ITAE sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada kriteria kualitas loop industri (IAE/ITAE sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kualitas loop industri (IAE/ITAE sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kriteria kualitas loop industri (IAE/ITAE sekilas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kualitas loop industri (IAE/ITAE sekilas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kualitas loop industri (IAE/ITAE sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kualitas loop industri (IAE/ITAE sekilas) diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kualitas loop industri (IAE/ITAE sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kualitas loop industri (IAE/ITAE sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada kriteria kualitas loop industri (IAE/ITAE sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kualitas loop industri (IAE/ITAE sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan kriteria kualitas loop industri (IAE/ITAE sekilas) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kriteria kualitas loop industri (IAE/ITAE sekilas) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas) dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria kualitas loop industri (IAE/ITAE sekilas) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kriteria kualitas loop industri (IAE/ITAE sekilas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria kualitas loop industri (IAE/ITAE sekilas) bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria kualitas loop industri (IAE/ITAE sekilas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) diambil kasus yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas), lalu kriteria kualitas loop industri (IAE/ITAE sekilas) dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria kualitas loop industri (IAE/ITAE sekilas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria kualitas loop industri (IAE/ITAE sekilas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)") dan subbab berikutnya ("Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kualitas loop industri (IAE/ITAE sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kualitas loop industri (IAE/ITAE sekilas) diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kualitas loop industri (IAE/ITAE sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kualitas loop industri (IAE/ITAE sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada kriteria kualitas loop industri (IAE/ITAE sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kualitas loop industri (IAE/ITAE sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami kriteria kualitas loop industri (IAE/ITAE sekilas) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID; Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID; Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID; Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aksi kontrol P pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — aksi kontrol P; kombinasi PI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aksi kontrol P, I, D dan kombinasi PI, PD, PID diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aksi kontrol P, I, D dan kombinasi PI, PD, PID pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aksi kontrol P dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aksi kontrol P yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aksi kontrol P, I, D dan kombinasi PI, PD, PID meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aksi kontrol P — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kegagalan model aksi kontrol P pada subbab ini</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aksi kontrol P dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (aksi kontrol P; kombinasi PI) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, kekeliruan khas pembaca adalah tertukar antara aksi kontrol P dan kombinasi PI, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aksi kontrol P — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aksi kontrol P dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — aksi kontrol P; kombinasi PI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aksi kontrol P, I, D dan kombinasi PI, PD, PID diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aksi kontrol P, I, D dan kombinasi PI, PD, PID pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aksi kontrol P dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aksi kontrol P yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aksi kontrol P dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aksi kontrol P dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (aksi kontrol P; kombinasi PI) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aksi kontrol P, I, D dan kombinasi PI, PD, PID ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aksi kontrol P tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aksi kontrol P dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aksi kontrol P, I, D dan kombinasi PI, PD, PID diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aksi kontrol P, I, D dan kombinasi PI, PD, PID pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aksi kontrol P dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aksi kontrol P yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Sintesis sementara mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aksi kontrol P — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aksi kontrol P dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aksi kontrol P, I, D dan kombinasi PI, PD, PID diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aksi kontrol P, I, D dan kombinasi PI, PD, PID pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aksi kontrol P dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aksi kontrol P yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aksi kontrol P, I, D dan kombinasi PI, PD, PID untuk dipakai pada bab berikutnya, "Mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah; Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas); Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas); Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kualitas loop industri (IAE/ITAE sekilas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kualitas loop industri (IAE/ITAE sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kualitas loop industri (IAE/ITAE sekilas) diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kualitas loop industri (IAE/ITAE sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kualitas loop industri (IAE/ITAE sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada kriteria kualitas loop industri (IAE/ITAE sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kualitas loop industri (IAE/ITAE sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kriteria kualitas loop industri (IAE/ITAE sekilas) meletakkan bekal bagi seluruh rangkaian mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kriteria kualitas loop industri (IAE/ITAE sekilas) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kualitas loop industri (IAE/ITAE sekilas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kualitas loop industri (IAE/ITAE sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (kriteria kualitas loop industri (IAE/ITAE sekilas)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kualitas loop industri (IAE/ITAE sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada kriteria kualitas loop industri (IAE/ITAE sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kualitas loop industri (IAE/ITAE sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kriteria kualitas loop industri (IAE/ITAE sekilas) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kriteria kualitas loop industri (IAE/ITAE sekilas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Pada akhir subbab, pembaca sanggup membedakan kriteria kualitas loop industri (IAE/ITAE sekilas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kualitas loop industri (IAE/ITAE sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — kriteria kualitas loop industri (IAE/ITAE sekilas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kualitas loop industri (IAE/ITAE sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada kriteria kualitas loop industri (IAE/ITAE sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kualitas loop industri (IAE/ITAE sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kriteria kualitas loop industri (IAE/ITAE sekilas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas) dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria kualitas loop industri (IAE/ITAE sekilas), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kualitas loop industri (IAE/ITAE sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria kualitas loop industri (IAE/ITAE sekilas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) yang memuat kriteria kualitas loop industri (IAE/ITAE sekilas): diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada kriteria kualitas loop industri (IAE/ITAE sekilas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria kualitas loop industri (IAE/ITAE sekilas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria kualitas loop industri (IAE/ITAE sekilas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)") dan subbab berikutnya ("Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria kualitas loop industri (IAE/ITAE sekilas) secara tepat dalam rangkaian mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kriteria kualitas loop industri (IAE/ITAE sekilas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kriteria kualitas loop industri (IAE/ITAE sekilas) dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas)</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria kualitas loop industri (IAE/ITAE sekilas) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — kriteria kualitas loop industri (IAE/ITAE sekilas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria kualitas loop industri (IAE/ITAE sekilas) diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria kualitas loop industri (IAE/ITAE sekilas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria kualitas loop industri (IAE/ITAE sekilas) dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada kriteria kualitas loop industri (IAE/ITAE sekilas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria kualitas loop industri (IAE/ITAE sekilas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria kualitas loop industri (IAE/ITAE sekilas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kriteria kualitas loop industri (IAE/ITAE sekilas)" sebagai bekal masuk; tanpa bekal itu, kriteria kualitas loop industri (IAE/ITAE sekilas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik kriteria kualitas loop industri (IAE/ITAE sekilas) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria kualitas loop industri (IAE/ITAE sekilas) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar aksi kontrol P, I, D dan kombinasi PI, PD, PID; Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah; Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID; Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok hubungan dasar aksi kontrol P pada subbab ini</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (aksi kontrol P; kombinasi PI) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aksi kontrol P, I, D dan kombinasi PI, PD, PID meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ke depan, hasilnya diteruskan ke "Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, kekeliruan khas pembaca adalah tertukar antara aksi kontrol P dan kombinasi PI, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aksi kontrol P dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Pokok PID langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aksi kontrol P, I, D dan kombinasi PI, PD, PID ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aksi kontrol P pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aksi kontrol P, I, D dan kombinasi PI, PD, PID langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aksi kontrol P tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kegagalan model aksi kontrol P pada subbab ini</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (aksi kontrol P; kombinasi PI) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aksi kontrol P — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aksi kontrol P dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aksi kontrol P, I, D dan kombinasi PI, PD, PID dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — aksi kontrol P; kombinasi PI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aksi kontrol P, I, D dan kombinasi PI, PD, PID bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID diambil kasus yang memuat aksi kontrol P, lalu aksi kontrol P, I, D dan kombinasi PI, PD, PID dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aksi kontrol P dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aksi kontrol P, I, D dan kombinasi PI, PD, PID harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aksi kontrol P dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (aksi kontrol P; kombinasi PI) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aksi kontrol P, I, D dan kombinasi PI, PD, PID ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aksi kontrol P, I, D dan kombinasi PI, PD, PID</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aksi kontrol P, I, D dan kombinasi PI, PD, PID secara tepat dalam rangkaian contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Pada akhir subbab, pembaca sanggup membedakan aksi kontrol P dari kombinasi PI dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aksi kontrol P dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID</li>
    <li>Pokok kombinasi PI pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aksi kontrol P, I, D dan kombinasi PI, PD, PID, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — aksi kontrol P; kombinasi PI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aksi kontrol P, I, D dan kombinasi PI, PD, PID.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID yang memuat aksi kontrol P: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aksi kontrol P diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aksi kontrol P, I, D dan kombinasi PI, PD, PID, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aksi kontrol P, I, D dan kombinasi PI, PD, PID" sebagai bekal masuk; tanpa bekal itu, aksi kontrol P, I, D dan kombinasi PI, PD, PID kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aksi kontrol P, I, D dan kombinasi PI, PD, PID untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: PID yang Bekerja: Proporsional, Integral, Derivatif, dan Penalaan. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Teori Sistem Kendali. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
