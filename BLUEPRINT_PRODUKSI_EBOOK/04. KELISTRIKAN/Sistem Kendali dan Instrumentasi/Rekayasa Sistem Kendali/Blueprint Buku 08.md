<h1>Kendali Adaptif, LQR, dan MPC</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Adaptive control (self-tuning); optimal control (LQR); LQG (Linear Quadratic Gaussian); MPC (Model Predictive Control). TIDAK membahas robust control H-infinity (belum dialokasikan — kandidat buku baru)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer loop tertutup G/(1+GH), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompensator lead mendahului fasa; lag mengikutinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC untuk dipakai pada bab berikutnya, "Pendalaman: MPC (Model Predictive Control)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kendali Adaptif, LQR, dan MPC dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pendalaman: MPC (Model Predictive Control)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar MPC (Model Predictive Control); Bukti, data, dan contoh pendukung MPC (Model Predictive Control); Salah tafsir yang lazim mengenai MPC (Model Predictive Control); Pertanyaan terbuka terkait MPC (Model Predictive Control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: MPC (Model Predictive Control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian pendalaman: MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: MPC (Model Predictive Control)</li>
    <li>Pokok hubungan dasar MPC (Model Predictive Control) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — MPC (Model Predictive Control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: MPC (Model Predictive Control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: MPC (Model Predictive Control). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, MPC (Model Predictive Control) meletakkan bekal bagi seluruh rangkaian pendalaman: MPC (Model Predictive Control). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada MPC (Model Predictive Control) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian pendalaman: MPC (Model Predictive Control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai MPC (Model Predictive Control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: MPC (Model Predictive Control)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung MPC (Model Predictive Control) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: MPC (Model Predictive Control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: MPC (Model Predictive Control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar MPC (Model Predictive Control)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian pendalaman: MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai MPC (Model Predictive Control) dalam pendalaman: MPC (Model Predictive Control)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti MPC (Model Predictive Control) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (MPC (Model Predictive Control)) diurai lebih dulu, sebab kekeliruan pada pendalaman: MPC (Model Predictive Control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur MPC (Model Predictive Control) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi MPC (Model Predictive Control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus MPC (Model Predictive Control) dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada MPC (Model Predictive Control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data MPC (Model Predictive Control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang MPC (Model Predictive Control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: MPC (Model Predictive Control). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung MPC (Model Predictive Control)") dan subbab berikutnya ("Pertanyaan terbuka terkait MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil MPC (Model Predictive Control) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada MPC (Model Predictive Control) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: MPC (Model Predictive Control). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer loop tertutup G/(1+GH), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian pendalaman: MPC (Model Predictive Control). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil MPC (Model Predictive Control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait MPC (Model Predictive Control) dalam pendalaman: MPC (Model Predictive Control)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: MPC (Model Predictive Control) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (MPC (Model Predictive Control)) diurai lebih dulu, sebab kekeliruan pada pendalaman: MPC (Model Predictive Control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada MPC (Model Predictive Control) bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal MPC (Model Predictive Control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: MPC (Model Predictive Control) diambil kasus yang memuat MPC (Model Predictive Control), lalu MPC (Model Predictive Control) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data MPC (Model Predictive Control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga MPC (Model Predictive Control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: MPC (Model Predictive Control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai MPC (Model Predictive Control)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: MPC (Model Predictive Control) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian pendalaman: MPC (Model Predictive Control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai MPC (Model Predictive Control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan MPC (Model Predictive Control) dalam pendalaman: MPC (Model Predictive Control)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti MPC (Model Predictive Control) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — MPC (Model Predictive Control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: MPC (Model Predictive Control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur MPC (Model Predictive Control) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi MPC (Model Predictive Control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus MPC (Model Predictive Control) dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada MPC (Model Predictive Control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data MPC (Model Predictive Control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang MPC (Model Predictive Control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: MPC (Model Predictive Control). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait MPC (Model Predictive Control)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil MPC (Model Predictive Control) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada MPC (Model Predictive Control) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: MPC (Model Predictive Control). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompensator lead mendahului fasa; lag mengikutinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian pendalaman: MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam MPC (Model Predictive Control) dalam pendalaman: MPC (Model Predictive Control)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (MPC (Model Predictive Control)) diurai lebih dulu, sebab kekeliruan pada pendalaman: MPC (Model Predictive Control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: MPC (Model Predictive Control). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: MPC (Model Predictive Control) untuk dipakai pada bab berikutnya, "Adaptive control (self-tuning)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Adaptive control (self-tuning)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian adaptive control (self-tuning) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar adaptive control (self-tuning); Mekanisme adaptive control (self-tuning) langkah demi langkah; Bukti, data, dan contoh pendukung adaptive control (self-tuning). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan adaptive control (self-tuning) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian adaptive control (self-tuning) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian adaptive control (self-tuning). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adaptive control (self-tuning) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian adaptive control (self-tuning) dalam adaptive control (self-tuning)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini adaptive control (self-tuning) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adaptive control (self-tuning) meletakkan bekal bagi seluruh rangkaian adaptive control (self-tuning). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan adaptive control (self-tuning) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian adaptive control (self-tuning). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adaptive control (self-tuning) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam adaptive control (self-tuning)</li>
    <li>Pokok hubungan dasar adaptive control (self-tuning) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam adaptive control (self-tuning). Ruang subbab sebelumnya ("Pengertian adaptive control (self-tuning) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme adaptive control (self-tuning) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian adaptive control (self-tuning) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme adaptive control (self-tuning) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan adaptive control (self-tuning) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada adaptive control (self-tuning), kekeliruan khas pembaca adalah tertukar antara adaptive control (self-tuning) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme adaptive control (self-tuning) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian adaptive control (self-tuning). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adaptive control (self-tuning) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme adaptive control (self-tuning) langkah demi langkah dalam adaptive control (self-tuning)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adaptive control (self-tuning), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (adaptive control (self-tuning)) diurai lebih dulu, sebab kekeliruan pada adaptive control (self-tuning) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adaptive control (self-tuning).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adaptive control (self-tuning), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang adaptive control (self-tuning) yang memuat adaptive control (self-tuning): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada adaptive control (self-tuning) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adaptive control (self-tuning) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adaptive control (self-tuning), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam adaptive control (self-tuning). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar adaptive control (self-tuning)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adaptive control (self-tuning) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian adaptive control (self-tuning). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adaptive control (self-tuning) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam adaptive control (self-tuning)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung adaptive control (self-tuning) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adaptive control (self-tuning), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adaptive control (self-tuning).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adaptive control (self-tuning), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang adaptive control (self-tuning) yang memuat adaptive control (self-tuning): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada adaptive control (self-tuning) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adaptive control (self-tuning) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adaptive control (self-tuning), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam adaptive control (self-tuning). Ruang subbab sebelumnya ("Mekanisme adaptive control (self-tuning) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme adaptive control (self-tuning) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian adaptive control (self-tuning). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adaptive control (self-tuning) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan adaptive control (self-tuning) dalam adaptive control (self-tuning)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adaptive control (self-tuning) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adaptive control (self-tuning) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adaptive control (self-tuning) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adaptive control (self-tuning) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada adaptive control (self-tuning), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adaptive control (self-tuning) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adaptive control (self-tuning) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam adaptive control (self-tuning). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung adaptive control (self-tuning)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adaptive control (self-tuning) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada adaptive control (self-tuning) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam adaptive control (self-tuning). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer loop tertutup G/(1+GH), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian adaptive control (self-tuning). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adaptive control (self-tuning) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam adaptive control (self-tuning) dalam adaptive control (self-tuning)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adaptive control (self-tuning) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adaptive control (self-tuning) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adaptive control (self-tuning) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adaptive control (self-tuning) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada adaptive control (self-tuning), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adaptive control (self-tuning) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adaptive control (self-tuning) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini adaptive control (self-tuning) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan adaptive control (self-tuning)") dan subbab berikutnya ("Sintesis sementara mengenai adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adaptive control (self-tuning) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian adaptive control (self-tuning). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adaptive control (self-tuning) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai adaptive control (self-tuning) dalam adaptive control (self-tuning)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini adaptive control (self-tuning) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal adaptive control (self-tuning) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan adaptive control (self-tuning) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian); Pertanyaan terbuka terkait LQG (Linear Quadratic Gaussian); Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil LQG (Linear Quadratic Gaussian) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian LQG (Linear Quadratic Gaussian) dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, LQG (Linear Quadratic Gaussian) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok hubungan dasar LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada LQG (Linear Quadratic Gaussian), kekeliruan khas pembaca adalah tertukar antara LQG (Linear Quadratic Gaussian) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil LQG (Linear Quadratic Gaussian) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait LQG (Linear Quadratic Gaussian) dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian) dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai LQG (Linear Quadratic Gaussian) dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada optimal control (LQR)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang LQG (Linear Quadratic Gaussian) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Besaran dan hubungan kunci pada optimal control (LQR)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar optimal control (LQR); Bukti, data, dan contoh pendukung optimal control (LQR); Penerapan optimal control (LQR) pada kasus nyata; Salah tafsir yang lazim mengenai optimal control (LQR). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada optimal control (LQR) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian besaran dan hubungan kunci pada optimal control (LQR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada optimal control (LQR)</li>
    <li>Pokok hubungan dasar optimal control (LQR) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada optimal control (LQR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada optimal control (LQR) diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada optimal control (LQR) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimal control (LQR) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada optimal control (LQR). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada optimal control (LQR) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimal control (LQR), kekeliruan khas pembaca adalah tertukar antara optimal control (LQR) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian besaran dan hubungan kunci pada optimal control (LQR). Pada akhir subbab, pembaca sanggup membedakan optimal control (LQR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada optimal control (LQR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada optimal control (LQR)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung optimal control (LQR) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimal control (LQR) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada optimal control (LQR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimal control (LQR) diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimal control (LQR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimal control (LQR) dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada optimal control (LQR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimal control (LQR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimal control (LQR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada optimal control (LQR). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar optimal control (LQR)") dan subbab berikutnya ("Penerapan optimal control (LQR) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan optimal control (LQR) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimal control (LQR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan optimal control (LQR) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian besaran dan hubungan kunci pada optimal control (LQR). Pada akhir subbab, pembaca sanggup membedakan optimal control (LQR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada optimal control (LQR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan optimal control (LQR) pada kasus nyata dalam besaran dan hubungan kunci pada optimal control (LQR)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimal control (LQR) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada optimal control (LQR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimal control (LQR) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimal control (LQR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimal control (LQR) dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada optimal control (LQR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimal control (LQR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimal control (LQR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada optimal control (LQR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung optimal control (LQR)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimal control (LQR) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada optimal control (LQR) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada optimal control (LQR). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian besaran dan hubungan kunci pada optimal control (LQR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai optimal control (LQR) dalam besaran dan hubungan kunci pada optimal control (LQR)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (optimal control (LQR)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada optimal control (LQR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada optimal control (LQR) yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada optimal control (LQR). Ruang subbab sebelumnya ("Penerapan optimal control (LQR) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan optimal control (LQR) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimal control (LQR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian besaran dan hubungan kunci pada optimal control (LQR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam optimal control (LQR) dalam besaran dan hubungan kunci pada optimal control (LQR)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimal control (LQR) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada optimal control (LQR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimal control (LQR) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimal control (LQR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimal control (LQR) dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada optimal control (LQR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimal control (LQR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimal control (LQR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada optimal control (LQR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada optimal control (LQR) untuk dipakai pada bab berikutnya, "Model teoretis untuk MPC (Model Predictive Control)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimal control (LQR) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model teoretis untuk MPC (Model Predictive Control)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian MPC (Model Predictive Control) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar MPC (Model Predictive Control); Mekanisme MPC (Model Predictive Control) langkah demi langkah; Batas keabsahan dan kegagalan model MPC (Model Predictive Control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk MPC (Model Predictive Control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian MPC (Model Predictive Control) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian model teoretis untuk MPC (Model Predictive Control). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil MPC (Model Predictive Control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian MPC (Model Predictive Control) dalam model teoretis untuk MPC (Model Predictive Control)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti MPC (Model Predictive Control) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk MPC (Model Predictive Control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur MPC (Model Predictive Control) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi MPC (Model Predictive Control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus MPC (Model Predictive Control) dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada MPC (Model Predictive Control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data MPC (Model Predictive Control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang MPC (Model Predictive Control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk MPC (Model Predictive Control) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, MPC (Model Predictive Control) meletakkan bekal bagi seluruh rangkaian model teoretis untuk MPC (Model Predictive Control). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil MPC (Model Predictive Control) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian model teoretis untuk MPC (Model Predictive Control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai MPC (Model Predictive Control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk MPC (Model Predictive Control)</li>
    <li>Pokok hubungan dasar MPC (Model Predictive Control) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk MPC (Model Predictive Control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk MPC (Model Predictive Control). Ruang subbab sebelumnya ("Pengertian MPC (Model Predictive Control) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme MPC (Model Predictive Control) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian MPC (Model Predictive Control) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme MPC (Model Predictive Control) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada MPC (Model Predictive Control) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme MPC (Model Predictive Control) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian model teoretis untuk MPC (Model Predictive Control). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil MPC (Model Predictive Control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme MPC (Model Predictive Control) langkah demi langkah dalam model teoretis untuk MPC (Model Predictive Control)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti MPC (Model Predictive Control) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — MPC (Model Predictive Control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk MPC (Model Predictive Control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur MPC (Model Predictive Control) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi MPC (Model Predictive Control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus MPC (Model Predictive Control) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada MPC (Model Predictive Control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data MPC (Model Predictive Control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang MPC (Model Predictive Control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk MPC (Model Predictive Control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar MPC (Model Predictive Control)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil MPC (Model Predictive Control) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada MPC (Model Predictive Control) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk MPC (Model Predictive Control). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian model teoretis untuk MPC (Model Predictive Control). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil MPC (Model Predictive Control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk MPC (Model Predictive Control)</li>
    <li>Pokok kegagalan model MPC (Model Predictive Control) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti MPC (Model Predictive Control) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk MPC (Model Predictive Control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur MPC (Model Predictive Control) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi MPC (Model Predictive Control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus MPC (Model Predictive Control) dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada MPC (Model Predictive Control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data MPC (Model Predictive Control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang MPC (Model Predictive Control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk MPC (Model Predictive Control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme MPC (Model Predictive Control) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme MPC (Model Predictive Control) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil MPC (Model Predictive Control) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian model teoretis untuk MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai MPC (Model Predictive Control) dalam model teoretis untuk MPC (Model Predictive Control)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti MPC (Model Predictive Control) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk MPC (Model Predictive Control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur MPC (Model Predictive Control) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi MPC (Model Predictive Control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus MPC (Model Predictive Control) dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada MPC (Model Predictive Control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data MPC (Model Predictive Control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang MPC (Model Predictive Control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk MPC (Model Predictive Control). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model MPC (Model Predictive Control)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil MPC (Model Predictive Control) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada MPC (Model Predictive Control) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk MPC (Model Predictive Control). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian model teoretis untuk MPC (Model Predictive Control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai MPC (Model Predictive Control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang MPC (Model Predictive Control) dalam model teoretis untuk MPC (Model Predictive Control)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: MPC (Model Predictive Control) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (MPC (Model Predictive Control)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk MPC (Model Predictive Control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada MPC (Model Predictive Control) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal MPC (Model Predictive Control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk MPC (Model Predictive Control) diambil kasus yang memuat MPC (Model Predictive Control), lalu MPC (Model Predictive Control) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data MPC (Model Predictive Control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga MPC (Model Predictive Control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk MPC (Model Predictive Control). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk MPC (Model Predictive Control) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang adaptive control (self-tuning)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk MPC (Model Predictive Control) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Batas keabsahan uraian tentang adaptive control (self-tuning)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar adaptive control (self-tuning); Bukti, data, dan contoh pendukung adaptive control (self-tuning); Penerapan adaptive control (self-tuning) pada kasus nyata; Batas keabsahan dan kegagalan model adaptive control (self-tuning). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang adaptive control (self-tuning) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian batas keabsahan uraian tentang adaptive control (self-tuning). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adaptive control (self-tuning) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang adaptive control (self-tuning)</li>
    <li>Pokok hubungan dasar adaptive control (self-tuning) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang adaptive control (self-tuning) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adaptive control (self-tuning) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang adaptive control (self-tuning). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang adaptive control (self-tuning) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada adaptive control (self-tuning), kekeliruan khas pembaca adalah tertukar antara adaptive control (self-tuning) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian batas keabsahan uraian tentang adaptive control (self-tuning). Pada akhir subbab, pembaca sanggup membedakan adaptive control (self-tuning) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang adaptive control (self-tuning).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang adaptive control (self-tuning)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung adaptive control (self-tuning) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang adaptive control (self-tuning). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar adaptive control (self-tuning)") dan subbab berikutnya ("Penerapan adaptive control (self-tuning) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan adaptive control (self-tuning) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang adaptive control (self-tuning) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan adaptive control (self-tuning) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian batas keabsahan uraian tentang adaptive control (self-tuning). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adaptive control (self-tuning) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan adaptive control (self-tuning) pada kasus nyata dalam batas keabsahan uraian tentang adaptive control (self-tuning)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adaptive control (self-tuning) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adaptive control (self-tuning) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adaptive control (self-tuning) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adaptive control (self-tuning) dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada adaptive control (self-tuning), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adaptive control (self-tuning) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adaptive control (self-tuning) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang adaptive control (self-tuning). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung adaptive control (self-tuning)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adaptive control (self-tuning) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada adaptive control (self-tuning) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang adaptive control (self-tuning). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian batas keabsahan uraian tentang adaptive control (self-tuning). Pada akhir subbab, pembaca sanggup membedakan adaptive control (self-tuning) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang adaptive control (self-tuning).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang adaptive control (self-tuning)</li>
    <li>Pokok kegagalan model adaptive control (self-tuning) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adaptive control (self-tuning) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adaptive control (self-tuning) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adaptive control (self-tuning) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adaptive control (self-tuning) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada adaptive control (self-tuning), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adaptive control (self-tuning) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adaptive control (self-tuning) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang adaptive control (self-tuning). Ruang subbab sebelumnya ("Penerapan adaptive control (self-tuning) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan adaptive control (self-tuning) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adaptive control (self-tuning) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian batas keabsahan uraian tentang adaptive control (self-tuning). Pada akhir subbab, pembaca sanggup membedakan adaptive control (self-tuning) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang adaptive control (self-tuning).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait adaptive control (self-tuning) dalam batas keabsahan uraian tentang adaptive control (self-tuning)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (adaptive control (self-tuning)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang adaptive control (self-tuning) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang adaptive control (self-tuning). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang adaptive control (self-tuning) untuk dipakai pada bab berikutnya, "Studi kasus: MPC (Model Predictive Control) pada sistem nyata". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang adaptive control (self-tuning) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Studi kasus: MPC (Model Predictive Control) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme MPC (Model Predictive Control) langkah demi langkah; Penerapan MPC (Model Predictive Control) pada kasus nyata; Salah tafsir yang lazim mengenai MPC (Model Predictive Control); Pertanyaan terbuka terkait MPC (Model Predictive Control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: MPC (Model Predictive Control) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme MPC (Model Predictive Control) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian studi kasus: MPC (Model Predictive Control) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil MPC (Model Predictive Control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme MPC (Model Predictive Control) langkah demi langkah dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: MPC (Model Predictive Control) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — MPC (Model Predictive Control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: MPC (Model Predictive Control) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada MPC (Model Predictive Control) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal MPC (Model Predictive Control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: MPC (Model Predictive Control) pada sistem nyata diambil kasus yang memuat MPC (Model Predictive Control), lalu MPC (Model Predictive Control) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data MPC (Model Predictive Control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga MPC (Model Predictive Control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata. Ruang subbab berikutnya ("Penerapan MPC (Model Predictive Control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, MPC (Model Predictive Control) meletakkan bekal bagi seluruh rangkaian studi kasus: MPC (Model Predictive Control) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan MPC (Model Predictive Control) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: MPC (Model Predictive Control) pada sistem nyata dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada MPC (Model Predictive Control), kekeliruan khas pembaca adalah tertukar antara MPC (Model Predictive Control) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan MPC (Model Predictive Control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian studi kasus: MPC (Model Predictive Control) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan MPC (Model Predictive Control) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan MPC (Model Predictive Control) pada kasus nyata dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: MPC (Model Predictive Control) pada sistem nyata yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme MPC (Model Predictive Control) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme MPC (Model Predictive Control) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada MPC (Model Predictive Control) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian studi kasus: MPC (Model Predictive Control) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil MPC (Model Predictive Control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai MPC (Model Predictive Control) dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti MPC (Model Predictive Control) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — MPC (Model Predictive Control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: MPC (Model Predictive Control) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur MPC (Model Predictive Control) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi MPC (Model Predictive Control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus MPC (Model Predictive Control) dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada MPC (Model Predictive Control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data MPC (Model Predictive Control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang MPC (Model Predictive Control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan MPC (Model Predictive Control) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan MPC (Model Predictive Control) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil MPC (Model Predictive Control) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada MPC (Model Predictive Control) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian studi kasus: MPC (Model Predictive Control) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil MPC (Model Predictive Control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait MPC (Model Predictive Control) dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: MPC (Model Predictive Control) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada MPC (Model Predictive Control) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal MPC (Model Predictive Control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: MPC (Model Predictive Control) pada sistem nyata diambil kasus yang memuat MPC (Model Predictive Control), lalu MPC (Model Predictive Control) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data MPC (Model Predictive Control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga MPC (Model Predictive Control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: MPC (Model Predictive Control) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai MPC (Model Predictive Control)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: MPC (Model Predictive Control) pada sistem nyata dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian studi kasus: MPC (Model Predictive Control) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai MPC (Model Predictive Control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang MPC (Model Predictive Control) dalam studi kasus: MPC (Model Predictive Control) pada sistem nyata</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti MPC (Model Predictive Control) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (MPC (Model Predictive Control)) diurai lebih dulu, sebab kekeliruan pada studi kasus: MPC (Model Predictive Control) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur MPC (Model Predictive Control) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi MPC (Model Predictive Control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus MPC (Model Predictive Control) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada MPC (Model Predictive Control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data MPC (Model Predictive Control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang MPC (Model Predictive Control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: MPC (Model Predictive Control) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: MPC (Model Predictive Control) pada sistem nyata untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil MPC (Model Predictive Control) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah; Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian); Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian); Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, LQG (Linear Quadratic Gaussian) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada LQG (Linear Quadratic Gaussian) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok kegagalan model LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian) dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada LQG (Linear Quadratic Gaussian), kekeliruan khas pembaca adalah tertukar antara LQG (Linear Quadratic Gaussian) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian) dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai LQG (Linear Quadratic Gaussian) dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang LQG (Linear Quadratic Gaussian) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini; Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah; Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian); Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian LQG (Linear Quadratic Gaussian) dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Ruang subbab berikutnya ("Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, LQG (Linear Quadratic Gaussian) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Ke depan, hasilnya diteruskan ke "Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada LQG (Linear Quadratic Gaussian), kekeliruan khas pembaca adalah tertukar antara LQG (Linear Quadratic Gaussian) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil LQG (Linear Quadratic Gaussian) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah") dan subbab berikutnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil LQG (Linear Quadratic Gaussian) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada LQG (Linear Quadratic Gaussian) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok kegagalan model LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian) dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan LQG (Linear Quadratic Gaussian)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada LQG (Linear Quadratic Gaussian) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada LQG (Linear Quadratic Gaussian), kekeliruan khas pembaca adalah tertukar antara LQG (Linear Quadratic Gaussian) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Contoh penerapan gagasan LQG (Linear Quadratic Gaussian)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian); Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata; Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan LQG (Linear Quadratic Gaussian) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian LQG (Linear Quadratic Gaussian) dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, LQG (Linear Quadratic Gaussian) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan LQG (Linear Quadratic Gaussian) dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil LQG (Linear Quadratic Gaussian) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian LQG (Linear Quadratic Gaussian) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada LQG (Linear Quadratic Gaussian) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompensator lead mendahului fasa; lag mengikutinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok kegagalan model LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan LQG (Linear Quadratic Gaussian) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil LQG (Linear Quadratic Gaussian) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian) dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada LQG (Linear Quadratic Gaussian) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai LQG (Linear Quadratic Gaussian) dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan LQG (Linear Quadratic Gaussian) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian); Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata; Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian); Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Ruang subbab berikutnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, LQG (Linear Quadratic Gaussian) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Ke depan, hasilnya diteruskan ke "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada LQG (Linear Quadratic Gaussian), kekeliruan khas pembaca adalah tertukar antara LQG (Linear Quadratic Gaussian) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok kegagalan model LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil LQG (Linear Quadratic Gaussian) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian) dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada LQG (Linear Quadratic Gaussian) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai LQG (Linear Quadratic Gaussian) dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami LQG (Linear Quadratic Gaussian) untuk dipakai pada bab berikutnya, "Keterkaitan optimal control (LQR) dengan bahasan lain di buku ini". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Keterkaitan optimal control (LQR) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian optimal control (LQR) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar optimal control (LQR); Mekanisme optimal control (LQR) langkah demi langkah; Penerapan optimal control (LQR) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan optimal control (LQR) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian optimal control (LQR) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian optimal control (LQR) dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan optimal control (LQR) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan optimal control (LQR) dengan bahasan lain di buku ini diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan optimal control (LQR) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimal control (LQR) meletakkan bekal bagi seluruh rangkaian keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan optimal control (LQR) dengan bahasan lain di buku ini dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimal control (LQR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar optimal control (LQR) pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan optimal control (LQR) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan optimal control (LQR) dengan bahasan lain di buku ini diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian optimal control (LQR) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme optimal control (LQR) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian optimal control (LQR) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme optimal control (LQR) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan optimal control (LQR) dengan bahasan lain di buku ini dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimal control (LQR), kekeliruan khas pembaca adalah tertukar antara optimal control (LQR) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme optimal control (LQR) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme optimal control (LQR) langkah demi langkah dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan optimal control (LQR) dengan bahasan lain di buku ini diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar optimal control (LQR)") dan subbab berikutnya ("Penerapan optimal control (LQR) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan optimal control (LQR) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan optimal control (LQR) dengan bahasan lain di buku ini dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimal control (LQR), kekeliruan khas pembaca adalah tertukar antara optimal control (LQR) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan optimal control (LQR) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimal control (LQR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan optimal control (LQR) pada kasus nyata dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimal control (LQR) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimal control (LQR) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimal control (LQR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimal control (LQR) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada optimal control (LQR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimal control (LQR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimal control (LQR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme optimal control (LQR) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme optimal control (LQR) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimal control (LQR) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada optimal control (LQR) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompensator lead mendahului fasa; lag mengikutinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan optimal control (LQR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai optimal control (LQR) dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimal control (LQR) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimal control (LQR) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimal control (LQR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimal control (LQR) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada optimal control (LQR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimal control (LQR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimal control (LQR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan optimal control (LQR) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan optimal control (LQR) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan optimal control (LQR) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimal control (LQR) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada optimal control (LQR) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan optimal control (LQR) dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan optimal control (LQR) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan optimal control (LQR) dengan bahasan lain di buku ini yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan optimal control (LQR) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai optimal control (LQR)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimal control (LQR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimal control (LQR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam optimal control (LQR) dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan optimal control (LQR) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan optimal control (LQR) dengan bahasan lain di buku ini diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan optimal control (LQR) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan optimal control (LQR) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami adaptive control (self-tuning)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan optimal control (LQR) dengan bahasan lain di buku ini dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami adaptive control (self-tuning)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme adaptive control (self-tuning) langkah demi langkah; Bukti, data, dan contoh pendukung adaptive control (self-tuning); Batas keabsahan dan kegagalan model adaptive control (self-tuning); Pertanyaan terbuka terkait adaptive control (self-tuning). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami adaptive control (self-tuning) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme adaptive control (self-tuning) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adaptive control (self-tuning). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adaptive control (self-tuning) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme adaptive control (self-tuning) langkah demi langkah dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adaptive control (self-tuning) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami adaptive control (self-tuning). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami adaptive control (self-tuning) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada adaptive control (self-tuning), kekeliruan khas pembaca adalah tertukar antara adaptive control (self-tuning) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adaptive control (self-tuning). Pada akhir subbab, pembaca sanggup membedakan adaptive control (self-tuning) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung adaptive control (self-tuning) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti adaptive control (self-tuning) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (adaptive control (self-tuning)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami adaptive control (self-tuning) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur adaptive control (self-tuning) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi adaptive control (self-tuning) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus adaptive control (self-tuning) dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada adaptive control (self-tuning), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data adaptive control (self-tuning) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang adaptive control (self-tuning) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning). Ruang subbab sebelumnya ("Mekanisme adaptive control (self-tuning) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme adaptive control (self-tuning) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil adaptive control (self-tuning) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adaptive control (self-tuning). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adaptive control (self-tuning) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning)</li>
    <li>Pokok kegagalan model adaptive control (self-tuning) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adaptive control (self-tuning), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (adaptive control (self-tuning)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami adaptive control (self-tuning) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adaptive control (self-tuning).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adaptive control (self-tuning), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami adaptive control (self-tuning) yang memuat adaptive control (self-tuning): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada adaptive control (self-tuning) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adaptive control (self-tuning) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adaptive control (self-tuning), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung adaptive control (self-tuning)") dan subbab berikutnya ("Pertanyaan terbuka terkait adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adaptive control (self-tuning). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adaptive control (self-tuning) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait adaptive control (self-tuning) dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model adaptive control (self-tuning)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami adaptive control (self-tuning) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adaptive control (self-tuning). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai adaptive control (self-tuning) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang adaptive control (self-tuning) dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adaptive control (self-tuning), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adaptive control (self-tuning).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adaptive control (self-tuning), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami adaptive control (self-tuning) yang memuat adaptive control (self-tuning): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada adaptive control (self-tuning) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adaptive control (self-tuning) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adaptive control (self-tuning), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait adaptive control (self-tuning)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami adaptive control (self-tuning). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adaptive control (self-tuning) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam adaptive control (self-tuning) dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adaptive control (self-tuning), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adaptive control (self-tuning).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adaptive control (self-tuning), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami adaptive control (self-tuning) yang memuat adaptive control (self-tuning): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada adaptive control (self-tuning) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adaptive control (self-tuning) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adaptive control (self-tuning), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami adaptive control (self-tuning). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami adaptive control (self-tuning) untuk dipakai pada bab berikutnya, "Pendalaman: optimal control (LQR)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendalaman: optimal control (LQR)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung optimal control (LQR); Pertanyaan terbuka terkait optimal control (LQR); Sejarah singkat pemahaman tentang optimal control (LQR); Perbandingan dengan pendekatan lain dalam optimal control (LQR). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: optimal control (LQR) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian pendalaman: optimal control (LQR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: optimal control (LQR)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung optimal control (LQR) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (optimal control (LQR)) diurai lebih dulu, sebab kekeliruan pada pendalaman: optimal control (LQR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: optimal control (LQR) yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: optimal control (LQR). Ruang subbab berikutnya ("Pertanyaan terbuka terkait optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimal control (LQR) meletakkan bekal bagi seluruh rangkaian pendalaman: optimal control (LQR). Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian pendalaman: optimal control (LQR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait optimal control (LQR) dalam pendalaman: optimal control (LQR)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (optimal control (LQR)) diurai lebih dulu, sebab kekeliruan pada pendalaman: optimal control (LQR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: optimal control (LQR) yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: optimal control (LQR). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung optimal control (LQR)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian pendalaman: optimal control (LQR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang optimal control (LQR) dalam pendalaman: optimal control (LQR)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: optimal control (LQR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: optimal control (LQR) diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: optimal control (LQR). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait optimal control (LQR)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: optimal control (LQR) dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian pendalaman: optimal control (LQR). Pada akhir subbab, pembaca sanggup membedakan optimal control (LQR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: optimal control (LQR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam optimal control (LQR) dalam pendalaman: optimal control (LQR)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (optimal control (LQR)) diurai lebih dulu, sebab kekeliruan pada pendalaman: optimal control (LQR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: optimal control (LQR) diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: optimal control (LQR). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang optimal control (LQR)") dan subbab berikutnya ("Sintesis sementara mengenai optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: optimal control (LQR) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian pendalaman: optimal control (LQR). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimal control (LQR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai optimal control (LQR) dalam pendalaman: optimal control (LQR)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: optimal control (LQR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: optimal control (LQR) yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: optimal control (LQR). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: optimal control (LQR) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai MPC (Model Predictive Control)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Bukti dan data mengenai MPC (Model Predictive Control)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme MPC (Model Predictive Control) langkah demi langkah; Bukti, data, dan contoh pendukung MPC (Model Predictive Control); Batas keabsahan dan kegagalan model MPC (Model Predictive Control); Pertanyaan terbuka terkait MPC (Model Predictive Control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai MPC (Model Predictive Control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme MPC (Model Predictive Control) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian bukti dan data mengenai MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme MPC (Model Predictive Control) langkah demi langkah dalam bukti dan data mengenai MPC (Model Predictive Control)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: MPC (Model Predictive Control) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai MPC (Model Predictive Control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada MPC (Model Predictive Control) bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal MPC (Model Predictive Control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai MPC (Model Predictive Control) diambil kasus yang memuat MPC (Model Predictive Control), lalu MPC (Model Predictive Control) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data MPC (Model Predictive Control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga MPC (Model Predictive Control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai MPC (Model Predictive Control). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, MPC (Model Predictive Control) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai MPC (Model Predictive Control). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai MPC (Model Predictive Control) dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada MPC (Model Predictive Control), kekeliruan khas pembaca adalah tertukar antara MPC (Model Predictive Control) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian bukti dan data mengenai MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai MPC (Model Predictive Control)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung MPC (Model Predictive Control) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — MPC (Model Predictive Control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai MPC (Model Predictive Control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai MPC (Model Predictive Control). Ruang subbab sebelumnya ("Mekanisme MPC (Model Predictive Control) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme MPC (Model Predictive Control) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian bukti dan data mengenai MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai MPC (Model Predictive Control)</li>
    <li>Pokok kegagalan model MPC (Model Predictive Control) pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai MPC (Model Predictive Control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai MPC (Model Predictive Control). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung MPC (Model Predictive Control)") dan subbab berikutnya ("Pertanyaan terbuka terkait MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian bukti dan data mengenai MPC (Model Predictive Control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai MPC (Model Predictive Control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait MPC (Model Predictive Control) dalam bukti dan data mengenai MPC (Model Predictive Control)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Unsur istilah yang menyusunnya (MPC (Model Predictive Control)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai MPC (Model Predictive Control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai MPC (Model Predictive Control). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model MPC (Model Predictive Control)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian bukti dan data mengenai MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang MPC (Model Predictive Control) dalam bukti dan data mengenai MPC (Model Predictive Control)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — MPC (Model Predictive Control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai MPC (Model Predictive Control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai MPC (Model Predictive Control). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait MPC (Model Predictive Control)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan MPC (Model Predictive Control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan MPC (Model Predictive Control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan MPC (Model Predictive Control) secara tepat dalam rangkaian bukti dan data mengenai MPC (Model Predictive Control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok MPC (Model Predictive Control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan MPC (Model Predictive Control) dalam bukti dan data mengenai MPC (Model Predictive Control)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah MPC (Model Predictive Control), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — MPC (Model Predictive Control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai MPC (Model Predictive Control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks MPC (Model Predictive Control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada MPC (Model Predictive Control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai MPC (Model Predictive Control) yang memuat MPC (Model Predictive Control): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada MPC (Model Predictive Control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada MPC (Model Predictive Control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada MPC (Model Predictive Control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai MPC (Model Predictive Control). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang MPC (Model Predictive Control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang MPC (Model Predictive Control)" sebagai bekal masuk; tanpa bekal itu, MPC (Model Predictive Control) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai MPC (Model Predictive Control) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang optimal control (LQR)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada MPC (Model Predictive Control) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Salah tafsir yang lazim tentang optimal control (LQR)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian optimal control (LQR) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar optimal control (LQR); Mekanisme optimal control (LQR) langkah demi langkah; Salah tafsir yang lazim mengenai optimal control (LQR). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang optimal control (LQR) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian optimal control (LQR) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian salah tafsir yang lazim tentang optimal control (LQR). Pada akhir subbab, pembaca sanggup membedakan optimal control (LQR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang optimal control (LQR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian optimal control (LQR) dalam salah tafsir yang lazim tentang optimal control (LQR)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang optimal control (LQR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang optimal control (LQR) yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang optimal control (LQR). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimal control (LQR) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang optimal control (LQR). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian salah tafsir yang lazim tentang optimal control (LQR). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimal control (LQR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang optimal control (LQR)</li>
    <li>Pokok hubungan dasar optimal control (LQR) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang optimal control (LQR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang optimal control (LQR) yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang optimal control (LQR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian optimal control (LQR) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme optimal control (LQR) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian optimal control (LQR) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme optimal control (LQR) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimal control (LQR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme optimal control (LQR) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian salah tafsir yang lazim tentang optimal control (LQR). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimal control (LQR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme optimal control (LQR) langkah demi langkah dalam salah tafsir yang lazim tentang optimal control (LQR)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimal control (LQR) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (optimal control (LQR)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang optimal control (LQR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimal control (LQR) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimal control (LQR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimal control (LQR) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada optimal control (LQR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimal control (LQR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimal control (LQR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang optimal control (LQR). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar optimal control (LQR)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimal control (LQR) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada optimal control (LQR) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang optimal control (LQR). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian salah tafsir yang lazim tentang optimal control (LQR). Pada akhir subbab, pembaca sanggup membedakan optimal control (LQR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang optimal control (LQR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai optimal control (LQR) dalam salah tafsir yang lazim tentang optimal control (LQR)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang optimal control (LQR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang optimal control (LQR) yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang optimal control (LQR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme optimal control (LQR) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme optimal control (LQR) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimal control (LQR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian salah tafsir yang lazim tentang optimal control (LQR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang optimal control (LQR) dalam salah tafsir yang lazim tentang optimal control (LQR)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang optimal control (LQR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang optimal control (LQR) diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang optimal control (LQR). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai optimal control (LQR)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang optimal control (LQR) dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian salah tafsir yang lazim tentang optimal control (LQR). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimal control (LQR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam optimal control (LQR) dalam salah tafsir yang lazim tentang optimal control (LQR)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang optimal control (LQR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang optimal control (LQR) diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang optimal control (LQR). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang optimal control (LQR) untuk dipakai pada bab berikutnya, "Studi kasus: optimal control (LQR) pada sistem nyata". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang optimal control (LQR) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus: optimal control (LQR) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar optimal control (LQR); Mekanisme optimal control (LQR) langkah demi langkah; Bukti, data, dan contoh pendukung optimal control (LQR); Batas keabsahan dan kegagalan model optimal control (LQR). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: optimal control (LQR) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian studi kasus: optimal control (LQR) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimal control (LQR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: optimal control (LQR) pada sistem nyata</li>
    <li>Pokok hubungan dasar optimal control (LQR) pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: optimal control (LQR) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: optimal control (LQR) pada sistem nyata yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: optimal control (LQR) pada sistem nyata. Ruang subbab berikutnya ("Mekanisme optimal control (LQR) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimal control (LQR) meletakkan bekal bagi seluruh rangkaian studi kasus: optimal control (LQR) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme optimal control (LQR) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimal control (LQR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme optimal control (LQR) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian studi kasus: optimal control (LQR) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme optimal control (LQR) langkah demi langkah dalam studi kasus: optimal control (LQR) pada sistem nyata</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimal control (LQR), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: optimal control (LQR) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimal control (LQR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimal control (LQR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: optimal control (LQR) pada sistem nyata yang memuat optimal control (LQR): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada optimal control (LQR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimal control (LQR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimal control (LQR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: optimal control (LQR) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar optimal control (LQR)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimal control (LQR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian studi kasus: optimal control (LQR) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimal control (LQR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: optimal control (LQR) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung optimal control (LQR) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimal control (LQR) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — optimal control (LQR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: optimal control (LQR) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimal control (LQR) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimal control (LQR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimal control (LQR) dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada optimal control (LQR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimal control (LQR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimal control (LQR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: optimal control (LQR) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme optimal control (LQR) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme optimal control (LQR) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimal control (LQR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian studi kasus: optimal control (LQR) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan optimal control (LQR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: optimal control (LQR) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: optimal control (LQR) pada sistem nyata</li>
    <li>Pokok kegagalan model optimal control (LQR) pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimal control (LQR) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: optimal control (LQR) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimal control (LQR) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimal control (LQR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimal control (LQR) dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada optimal control (LQR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimal control (LQR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimal control (LQR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: optimal control (LQR) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung optimal control (LQR)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan optimal control (LQR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimal control (LQR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan optimal control (LQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimal control (LQR) secara tepat dalam rangkaian studi kasus: optimal control (LQR) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimal control (LQR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan optimal control (LQR) dalam studi kasus: optimal control (LQR) pada sistem nyata</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimal control (LQR) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — optimal control (LQR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: optimal control (LQR) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimal control (LQR) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimal control (LQR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: optimal control (LQR) pada sistem nyata diambil kasus yang memuat optimal control (LQR), lalu optimal control (LQR) dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimal control (LQR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimal control (LQR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: optimal control (LQR) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model optimal control (LQR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model optimal control (LQR)" sebagai bekal masuk; tanpa bekal itu, optimal control (LQR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: optimal control (LQR) pada sistem nyata untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: optimal control (LQR) pada sistem nyata dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimal control (LQR), kekeliruan khas pembaca adalah tertukar antara optimal control (LQR) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian); Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata; Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian); Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok hubungan dasar LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — LQG (Linear Quadratic Gaussian) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Ruang subbab berikutnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, LQG (Linear Quadratic Gaussian) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Ke depan, hasilnya diteruskan ke "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada LQG (Linear Quadratic Gaussian) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada LQG (Linear Quadratic Gaussian) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompensator lead mendahului fasa; lag mengikutinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian) dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian) dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada LQG (Linear Quadratic Gaussian) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompensator lead mendahului fasa; lag mengikutinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam LQG (Linear Quadratic Gaussian) dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai LQG (Linear Quadratic Gaussian) dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) untuk dipakai pada bab berikutnya, "Pendalaman: LQG (Linear Quadratic Gaussian)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada LQG (Linear Quadratic Gaussian) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pendalaman: LQG (Linear Quadratic Gaussian)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian); Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah; Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian); Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: LQG (Linear Quadratic Gaussian) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian pendalaman: LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok hubungan dasar LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: LQG (Linear Quadratic Gaussian). Ruang subbab berikutnya ("Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, LQG (Linear Quadratic Gaussian) meletakkan bekal bagi seluruh rangkaian pendalaman: LQG (Linear Quadratic Gaussian). Ke depan, hasilnya diteruskan ke "Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: LQG (Linear Quadratic Gaussian) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada LQG (Linear Quadratic Gaussian), kekeliruan khas pembaca adalah tertukar antara LQG (Linear Quadratic Gaussian) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian pendalaman: LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah dalam pendalaman: LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada LQG (Linear Quadratic Gaussian) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian pendalaman: LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah LQG (Linear Quadratic Gaussian), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks LQG (Linear Quadratic Gaussian).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada LQG (Linear Quadratic Gaussian), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: LQG (Linear Quadratic Gaussian) yang memuat LQG (Linear Quadratic Gaussian): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada LQG (Linear Quadratic Gaussian) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada LQG (Linear Quadratic Gaussian) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada LQG (Linear Quadratic Gaussian), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah") dan subbab berikutnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme LQG (Linear Quadratic Gaussian) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian pendalaman: LQG (Linear Quadratic Gaussian). Pada akhir subbab, pembaca sanggup membedakan LQG (Linear Quadratic Gaussian) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: LQG (Linear Quadratic Gaussian).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata dalam pendalaman: LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: LQG (Linear Quadratic Gaussian) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: LQG (Linear Quadratic Gaussian) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada LQG (Linear Quadratic Gaussian), kekeliruan khas pembaca adalah tertukar antara LQG (Linear Quadratic Gaussian) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian pendalaman: LQG (Linear Quadratic Gaussian). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai LQG (Linear Quadratic Gaussian) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: LQG (Linear Quadratic Gaussian)</li>
    <li>Pokok kegagalan model LQG (Linear Quadratic Gaussian) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti LQG (Linear Quadratic Gaussian) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — LQG (Linear Quadratic Gaussian) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: LQG (Linear Quadratic Gaussian). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur LQG (Linear Quadratic Gaussian) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi LQG (Linear Quadratic Gaussian) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus LQG (Linear Quadratic Gaussian) dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada LQG (Linear Quadratic Gaussian), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data LQG (Linear Quadratic Gaussian) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang LQG (Linear Quadratic Gaussian) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan LQG (Linear Quadratic Gaussian) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil LQG (Linear Quadratic Gaussian) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai LQG (Linear Quadratic Gaussian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan LQG (Linear Quadratic Gaussian) secara tepat dalam rangkaian pendalaman: LQG (Linear Quadratic Gaussian). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok LQG (Linear Quadratic Gaussian) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai LQG (Linear Quadratic Gaussian) dalam pendalaman: LQG (Linear Quadratic Gaussian)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: LQG (Linear Quadratic Gaussian) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (LQG (Linear Quadratic Gaussian)) diurai lebih dulu, sebab kekeliruan pada pendalaman: LQG (Linear Quadratic Gaussian) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada LQG (Linear Quadratic Gaussian) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal LQG (Linear Quadratic Gaussian) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: LQG (Linear Quadratic Gaussian) diambil kasus yang memuat LQG (Linear Quadratic Gaussian), lalu LQG (Linear Quadratic Gaussian) dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data LQG (Linear Quadratic Gaussian) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga LQG (Linear Quadratic Gaussian) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: LQG (Linear Quadratic Gaussian). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model LQG (Linear Quadratic Gaussian)" sebagai bekal masuk; tanpa bekal itu, LQG (Linear Quadratic Gaussian) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: LQG (Linear Quadratic Gaussian) untuk dipakai pada bab berikutnya, "Mekanisme di balik adaptive control (self-tuning)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: LQG (Linear Quadratic Gaussian) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Mekanisme di balik adaptive control (self-tuning)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung adaptive control (self-tuning); Salah tafsir yang lazim mengenai adaptive control (self-tuning); Pertanyaan terbuka terkait adaptive control (self-tuning); Sejarah singkat pemahaman tentang adaptive control (self-tuning). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik adaptive control (self-tuning) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian mekanisme di balik adaptive control (self-tuning). Pada akhir subbab, pembaca sanggup membedakan adaptive control (self-tuning) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik adaptive control (self-tuning).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik adaptive control (self-tuning)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung adaptive control (self-tuning) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Unsur istilah yang menyusunnya (adaptive control (self-tuning)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik adaptive control (self-tuning) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik adaptive control (self-tuning). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, adaptive control (self-tuning) meletakkan bekal bagi seluruh rangkaian mekanisme di balik adaptive control (self-tuning). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik adaptive control (self-tuning) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian mekanisme di balik adaptive control (self-tuning). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adaptive control (self-tuning) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai adaptive control (self-tuning) dalam mekanisme di balik adaptive control (self-tuning)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adaptive control (self-tuning), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adaptive control (self-tuning).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adaptive control (self-tuning), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik adaptive control (self-tuning) yang memuat adaptive control (self-tuning): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada adaptive control (self-tuning) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adaptive control (self-tuning) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adaptive control (self-tuning), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik adaptive control (self-tuning). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung adaptive control (self-tuning)") dan subbab berikutnya ("Pertanyaan terbuka terkait adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada adaptive control (self-tuning) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian mekanisme di balik adaptive control (self-tuning). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adaptive control (self-tuning) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait adaptive control (self-tuning) dalam mekanisme di balik adaptive control (self-tuning)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: adaptive control (self-tuning) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada adaptive control (self-tuning) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal adaptive control (self-tuning) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik adaptive control (self-tuning) diambil kasus yang memuat adaptive control (self-tuning), lalu adaptive control (self-tuning) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data adaptive control (self-tuning) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga adaptive control (self-tuning) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik adaptive control (self-tuning). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai adaptive control (self-tuning)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik adaptive control (self-tuning) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian mekanisme di balik adaptive control (self-tuning). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil adaptive control (self-tuning) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang adaptive control (self-tuning) dalam mekanisme di balik adaptive control (self-tuning)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adaptive control (self-tuning), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — adaptive control (self-tuning) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik adaptive control (self-tuning), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adaptive control (self-tuning).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adaptive control (self-tuning), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik adaptive control (self-tuning) yang memuat adaptive control (self-tuning): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada adaptive control (self-tuning) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adaptive control (self-tuning) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adaptive control (self-tuning), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik adaptive control (self-tuning). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait adaptive control (self-tuning)") dan subbab berikutnya ("Sintesis sementara mengenai adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai adaptive control (self-tuning)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai adaptive control (self-tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan adaptive control (self-tuning) secara tepat dalam rangkaian mekanisme di balik adaptive control (self-tuning). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok adaptive control (self-tuning) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai adaptive control (self-tuning) dalam mekanisme di balik adaptive control (self-tuning)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah adaptive control (self-tuning), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — adaptive control (self-tuning) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik adaptive control (self-tuning). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks adaptive control (self-tuning).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada adaptive control (self-tuning), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik adaptive control (self-tuning) yang memuat adaptive control (self-tuning): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada adaptive control (self-tuning) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada adaptive control (self-tuning) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada adaptive control (self-tuning), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik adaptive control (self-tuning). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang adaptive control (self-tuning)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang adaptive control (self-tuning)" sebagai bekal masuk; tanpa bekal itu, adaptive control (self-tuning) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik adaptive control (self-tuning) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kendali Adaptif, LQR, dan MPC" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompensator lead mendahului fasa; lag mengikutinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kendali Adaptif, LQR, dan MPC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Rekayasa Sistem Kendali. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
