<h1>DCS dan SCADA: Arsitektur dan Aplikasi</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> DCS (distributed control system); SCADA (supervisory control and data acquisition); PLC vs DCS; historian; aplikasi di kilang minyak dan pembangkit. TIDAK membahas cybersecurity OT (dibahas di bidang 08 ILMU KOMPUTER, rumpun Keamanan Siber dan Ethical Hacking)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem katup kendali adalah elemen kendali akhir loop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi dengan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem loop 4-20 mA membawa nilai proses dari transmitter diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kalibrator loop mensimulasikan transmitter saat troubleshooting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi dengan pakem katup kendali adalah elemen kendali akhir loop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem loop 4-20 mA membawa nilai proses dari transmitter pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: DCS dan SCADA: Arsitektur dan Aplikasi untuk dipakai pada bab berikutnya, "Mekanisme di balik historian". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem loop 4-20 mA membawa nilai proses dari transmitter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme di balik historian</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian historian dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar historian; Mekanisme historian langkah demi langkah; Batas keabsahan dan kegagalan model historian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik historian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian historian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian mekanisme di balik historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian historian dalam mekanisme di balik historian</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik historian. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, historian meletakkan bekal bagi seluruh rangkaian mekanisme di balik historian. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem loop 4-20 mA membawa nilai proses dari transmitter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian mekanisme di balik historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik historian</li>
    <li>Pokok hubungan dasar historian pada subbab ini</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik historian. Ruang subbab sebelumnya ("Pengertian historian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme historian langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian historian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme historian langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme historian langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian mekanisme di balik historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme historian langkah demi langkah dalam mekanisme di balik historian</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem katup kendali adalah elemen kendali akhir loop pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik historian. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar historian") dan subbab berikutnya ("Batas keabsahan dan kegagalan model historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian mekanisme di balik historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik historian</li>
    <li>Pokok kegagalan model historian pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — katup kendali adalah elemen kendali akhir loop. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik historian. Ruang subbab sebelumnya ("Mekanisme historian langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme historian langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik historian dengan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian mekanisme di balik historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan historian dalam mekanisme di balik historian</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model historian") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem loop 4-20 mA membawa nilai proses dari transmitter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian mekanisme di balik historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam historian dalam mekanisme di balik historian</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik historian. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik historian untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang PLC vs DCS". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sejarah perkembangan pemahaman tentang PLC vs DCS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian PLC vs DCS dan kedudukannya dalam bab ini; Mekanisme PLC vs DCS langkah demi langkah; Batas keabsahan dan kegagalan model PLC vs DCS; Pertanyaan terbuka terkait PLC vs DCS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang PLC vs DCS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PLC vs DCS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PLC vs DCS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PLC vs DCS dalam sejarah perkembangan pemahaman tentang PLC vs DCS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang PLC vs DCS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem katup kendali adalah elemen kendali akhir loop diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Ruang subbab berikutnya ("Mekanisme PLC vs DCS langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC vs DCS meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang PLC vs DCS. Ke depan, hasilnya diteruskan ke "Mekanisme PLC vs DCS langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrator loop mensimulasikan transmitter saat troubleshooting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme PLC vs DCS langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PLC vs DCS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PLC vs DCS langkah demi langkah dalam sejarah perkembangan pemahaman tentang PLC vs DCS</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Unsur istilah yang menyusunnya (PLC vs DCS) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang PLC vs DCS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Ruang subbab sebelumnya ("Pengertian PLC vs DCS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PLC vs DCS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem loop 4-20 mA membawa nilai proses dari transmitter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC vs DCS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PLC vs DCS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang PLC vs DCS</li>
    <li>Pokok kegagalan model PLC vs DCS pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Ruang subbab sebelumnya ("Mekanisme PLC vs DCS langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PLC vs DCS langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem katup kendali adalah elemen kendali akhir loop; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PLC vs DCS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PLC vs DCS dalam sejarah perkembangan pemahaman tentang PLC vs DCS</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrator loop mensimulasikan transmitter saat troubleshooting diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PLC vs DCS") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PLC vs DCS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PLC vs DCS dalam sejarah perkembangan pemahaman tentang PLC vs DCS</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC vs DCS dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC vs DCS bertumpu pada pakem kelompok ini: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC vs DCS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang PLC vs DCS diambil kasus yang memuat PLC vs DCS, lalu PLC vs DCS dikerjakan mengikuti pakem kalibrator loop mensimulasikan transmitter saat troubleshooting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC vs DCS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC vs DCS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PLC vs DCS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang PLC vs DCS dengan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PLC vs DCS. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang PLC vs DCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PLC vs DCS dalam sejarah perkembangan pemahaman tentang PLC vs DCS</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang PLC vs DCS untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan PLC vs DCS". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem loop 4-20 mA membawa nilai proses dari transmitter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC vs DCS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang PLC vs DCS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan PLC vs DCS</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian PLC vs DCS dan kedudukannya dalam bab ini; Mekanisme PLC vs DCS langkah demi langkah; Penerapan PLC vs DCS pada kasus nyata; Batas keabsahan dan kegagalan model PLC vs DCS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan PLC vs DCS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PLC vs DCS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian contoh penerapan gagasan PLC vs DCS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PLC vs DCS dalam contoh penerapan gagasan PLC vs DCS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC vs DCS dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC vs DCS bertumpu pada pakem kelompok ini: katup kendali adalah elemen kendali akhir loop. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC vs DCS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan PLC vs DCS diambil kasus yang memuat PLC vs DCS, lalu PLC vs DCS dikerjakan mengikuti pakem kalibrator loop mensimulasikan transmitter saat troubleshooting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC vs DCS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC vs DCS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme PLC vs DCS langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC vs DCS meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan PLC vs DCS. Ke depan, hasilnya diteruskan ke "Mekanisme PLC vs DCS langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan PLC vs DCS dengan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme PLC vs DCS langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian contoh penerapan gagasan PLC vs DCS. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan PLC vs DCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PLC vs DCS langkah demi langkah dalam contoh penerapan gagasan PLC vs DCS</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Unsur istilah yang menyusunnya (PLC vs DCS) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan PLC vs DCS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PLC vs DCS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan PLC vs DCS pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PLC vs DCS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan PLC vs DCS pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC vs DCS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan PLC vs DCS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem loop 4-20 mA membawa nilai proses dari transmitter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan PLC vs DCS pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian contoh penerapan gagasan PLC vs DCS. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan PLC vs DCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PLC vs DCS pada kasus nyata dalam contoh penerapan gagasan PLC vs DCS</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan PLC vs DCS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrator loop mensimulasikan transmitter saat troubleshooting diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme PLC vs DCS langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PLC vs DCS langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem loop 4-20 mA membawa nilai proses dari transmitter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PLC vs DCS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (katup kendali adalah elemen kendali akhir loop); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian contoh penerapan gagasan PLC vs DCS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan PLC vs DCS</li>
    <li>Pokok kegagalan model PLC vs DCS pada subbab ini</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PLC vs DCS. Ruang subbab sebelumnya ("Penerapan PLC vs DCS pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PLC vs DCS pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem katup kendali adalah elemen kendali akhir loop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian contoh penerapan gagasan PLC vs DCS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PLC vs DCS dalam contoh penerapan gagasan PLC vs DCS</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; kerangka kerja terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan PLC vs DCS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan PLC vs DCS. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PLC vs DCS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC vs DCS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan PLC vs DCS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem loop 4-20 mA membawa nilai proses dari transmitter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian contoh penerapan gagasan PLC vs DCS. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan PLC vs DCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PLC vs DCS dalam contoh penerapan gagasan PLC vs DCS</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC vs DCS dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrator loop mensimulasikan transmitter saat troubleshooting. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC vs DCS bertumpu pada pakem kelompok ini: katup kendali adalah elemen kendali akhir loop. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC vs DCS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan PLC vs DCS diambil kasus yang memuat PLC vs DCS, lalu PLC vs DCS dikerjakan mengikuti pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC vs DCS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC vs DCS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PLC vs DCS") dan subbab berikutnya ("Sintesis sementara mengenai PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan PLC vs DCS dengan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PLC vs DCS, kekeliruan khas pembaca adalah tertukar antara PLC vs DCS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian contoh penerapan gagasan PLC vs DCS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PLC vs DCS dalam contoh penerapan gagasan PLC vs DCS</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Unsur istilah yang menyusunnya (PLC vs DCS) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan PLC vs DCS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan PLC vs DCS untuk dipakai pada bab berikutnya, "Teknik analisis terkait historian". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait historian</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian historian dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar historian; Mekanisme historian langkah demi langkah; Bukti, data, dan contoh pendukung historian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait historian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian historian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian teknik analisis terkait historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian historian dalam teknik analisis terkait historian</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem kalibrator loop mensimulasikan transmitter saat troubleshooting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait historian. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, historian meletakkan bekal bagi seluruh rangkaian teknik analisis terkait historian. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait historian dengan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian teknik analisis terkait historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait historian</li>
    <li>Pokok hubungan dasar historian pada subbab ini</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait historian. Ruang subbab sebelumnya ("Pengertian historian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme historian langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian historian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme historian langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem katup kendali adalah elemen kendali akhir loop, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme historian langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian teknik analisis terkait historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme historian langkah demi langkah dalam teknik analisis terkait historian</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem katup kendali adalah elemen kendali akhir loop pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar historian") dan subbab berikutnya ("Bukti, data, dan contoh pendukung historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian teknik analisis terkait historian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait historian</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung historian pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme historian langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme historian langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian teknik analisis terkait historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai historian dalam teknik analisis terkait historian</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait historian untuk dipakai pada bab berikutnya, "Pendalaman: historian". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem loop 4-20 mA membawa nilai proses dari transmitter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pendalaman: historian</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian historian dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model historian; Salah tafsir yang lazim mengenai historian; Pertanyaan terbuka terkait historian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: historian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian historian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pendalaman: historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian historian dalam pendalaman: historian</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — katup kendali adalah elemen kendali akhir loop. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: historian. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, historian meletakkan bekal bagi seluruh rangkaian pendalaman: historian. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: historian dengan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pendalaman: historian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: historian</li>
    <li>Pokok kegagalan model historian pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem katup kendali adalah elemen kendali akhir loop diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian historian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian historian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pendalaman: historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai historian dalam pendalaman: historian</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada pendalaman: historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: kalibrator loop mensimulasikan transmitter saat troubleshooting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: historian. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model historian") dan subbab berikutnya ("Pertanyaan terbuka terkait historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: historian dengan pakem katup kendali adalah elemen kendali akhir loop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada historian, kekeliruan khas pembaca adalah tertukar antara historian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pendalaman: historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait historian dalam pendalaman: historian</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; kerangka kerja terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai historian") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pendalaman: historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan historian dalam pendalaman: historian</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: historian. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: historian untuk dipakai pada bab berikutnya, "Historian". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem katup kendali adalah elemen kendali akhir loop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada historian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (loop 4-20 mA membawa nilai proses dari transmitter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Historian</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian historian dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung historian; Penerapan historian pada kasus nyata; Salah tafsir yang lazim mengenai historian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan historian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian historian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian historian dalam historian</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: kalibrator loop mensimulasikan transmitter saat troubleshooting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam historian. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, historian meletakkan bekal bagi seluruh rangkaian historian. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan historian dengan pakem katup kendali adalah elemen kendali akhir loop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian historian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam historian</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung historian pada subbab ini</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian historian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan historian pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian historian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan historian pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem loop 4-20 mA membawa nilai proses dari transmitter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan historian pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan historian pada kasus nyata dalam historian</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam historian. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung historian") dan subbab berikutnya ("Salah tafsir yang lazim mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian historian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai historian dalam historian</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; kerangka kerja terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem katup kendali adalah elemen kendali akhir loop diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan historian pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan historian pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrator loop mensimulasikan transmitter saat troubleshooting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada historian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HART menumpangkan FSK 1200 baud di atas 4-20 mA); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang historian dalam historian</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam historian. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai historian") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem loop 4-20 mA membawa nilai proses dari transmitter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan historian dalam historian</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; kerangka kerja terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang historian") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada historian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (loop 4-20 mA membawa nilai proses dari transmitter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian historian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam historian dalam historian</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal historian untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar historian". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pertanyaan terbuka seputar historian</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian historian dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar historian; Penerapan historian pada kasus nyata; Pertanyaan terbuka terkait historian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar historian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian historian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pertanyaan terbuka seputar historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian historian dalam pertanyaan terbuka seputar historian</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar historian dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, historian meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar historian. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar historian dengan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pertanyaan terbuka seputar historian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar historian</li>
    <li>Pokok hubungan dasar historian pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian historian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan historian pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian historian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan historian pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar historian dengan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada historian, kekeliruan khas pembaca adalah tertukar antara historian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan historian pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pertanyaan terbuka seputar historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan historian pada kasus nyata dalam pertanyaan terbuka seputar historian</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — katup kendali adalah elemen kendali akhir loop. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar historian. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar historian") dan subbab berikutnya ("Pertanyaan terbuka terkait historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar historian dengan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada historian, kekeliruan khas pembaca adalah tertukar antara historian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pertanyaan terbuka seputar historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait historian dalam pertanyaan terbuka seputar historian</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar historian. Ruang subbab sebelumnya ("Penerapan historian pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan historian pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pertanyaan terbuka seputar historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam historian dalam pertanyaan terbuka seputar historian</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem loop 4-20 mA membawa nilai proses dari transmitter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait historian") dan subbab berikutnya ("Sintesis sementara mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar historian dengan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian pertanyaan terbuka seputar historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai historian dalam pertanyaan terbuka seputar historian</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; kerangka kerja terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem katup kendali adalah elemen kendali akhir loop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar historian. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar historian untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar PLC vs DCS". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar historian dengan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pertanyaan terbuka seputar PLC vs DCS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui batas keabsahan dan kegagalan model PLC vs DCS; Salah tafsir yang lazim mengenai PLC vs DCS; Pertanyaan terbuka terkait PLC vs DCS; Teknik pengukuran yang terkait dengan PLC vs DCS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar PLC vs DCS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pertanyaan terbuka seputar PLC vs DCS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar PLC vs DCS</li>
    <li>Pokok kegagalan model PLC vs DCS pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Unsur istilah yang menyusunnya (PLC vs DCS) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar PLC vs DCS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar PLC vs DCS. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC vs DCS meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar PLC vs DCS. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pertanyaan terbuka seputar PLC vs DCS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC vs DCS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PLC vs DCS dalam pertanyaan terbuka seputar PLC vs DCS</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (PLC vs DCS) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar PLC vs DCS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar PLC vs DCS. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PLC vs DCS") dan subbab berikutnya ("Pertanyaan terbuka terkait PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PLC vs DCS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pertanyaan terbuka seputar PLC vs DCS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC vs DCS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PLC vs DCS dalam pertanyaan terbuka seputar PLC vs DCS</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar PLC vs DCS. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PLC vs DCS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem katup kendali adalah elemen kendali akhir loop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pertanyaan terbuka seputar PLC vs DCS. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar PLC vs DCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PLC vs DCS dalam pertanyaan terbuka seputar PLC vs DCS</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PLC vs DCS") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC vs DCS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar PLC vs DCS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pertanyaan terbuka seputar PLC vs DCS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC vs DCS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PLC vs DCS dalam pertanyaan terbuka seputar PLC vs DCS</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC vs DCS dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — katup kendali adalah elemen kendali akhir loop. Unsur istilah yang menyusunnya (PLC vs DCS) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar PLC vs DCS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC vs DCS bertumpu pada pakem kelompok ini: kalibrator loop mensimulasikan transmitter saat troubleshooting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC vs DCS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar PLC vs DCS diambil kasus yang memuat PLC vs DCS, lalu PLC vs DCS dikerjakan mengikuti pakem loop 4-20 mA membawa nilai proses dari transmitter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC vs DCS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC vs DCS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar PLC vs DCS. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PLC vs DCS") dan subbab berikutnya ("Sintesis sementara mengenai PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar PLC vs DCS dengan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pertanyaan terbuka seputar PLC vs DCS. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar PLC vs DCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PLC vs DCS dalam pertanyaan terbuka seputar PLC vs DCS</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar PLC vs DCS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem loop 4-20 mA membawa nilai proses dari transmitter diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar PLC vs DCS. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar PLC vs DCS untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang historian". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Salah tafsir yang lazim tentang historian</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian historian dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung historian; Salah tafsir yang lazim mengenai historian; Pertanyaan terbuka terkait historian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang historian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian historian dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian salah tafsir yang lazim tentang historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian historian dalam salah tafsir yang lazim tentang historian</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang historian dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, historian meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang historian. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian salah tafsir yang lazim tentang historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang historian</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung historian pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem katup kendali adalah elemen kendali akhir loop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian historian dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian historian dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang historian dengan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian salah tafsir yang lazim tentang historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai historian dalam salah tafsir yang lazim tentang historian</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang historian. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung historian") dan subbab berikutnya ("Pertanyaan terbuka terkait historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang historian dengan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada historian, kekeliruan khas pembaca adalah tertukar antara historian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian salah tafsir yang lazim tentang historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait historian dalam salah tafsir yang lazim tentang historian</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai historian") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian salah tafsir yang lazim tentang historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan historian dalam salah tafsir yang lazim tentang historian</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang historian. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait historian") dan subbab berikutnya ("Sintesis sementara mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem katup kendali adalah elemen kendali akhir loop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada historian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (loop 4-20 mA membawa nilai proses dari transmitter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian salah tafsir yang lazim tentang historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai historian dalam salah tafsir yang lazim tentang historian</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrator loop mensimulasikan transmitter saat troubleshooting diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang historian dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang historian untuk dipakai pada bab berikutnya, "Studi kasus: historian pada sistem nyata". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi kasus: historian pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar historian; Bukti, data, dan contoh pendukung historian; Penerapan historian pada kasus nyata; Batas keabsahan dan kegagalan model historian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: historian pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian studi kasus: historian pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: historian pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: historian pada sistem nyata</li>
    <li>Pokok hubungan dasar historian pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: historian pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: historian pada sistem nyata yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: historian pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, historian meletakkan bekal bagi seluruh rangkaian studi kasus: historian pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada historian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (loop 4-20 mA membawa nilai proses dari transmitter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian studi kasus: historian pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: historian pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung historian pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: historian pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: historian pada sistem nyata yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem loop 4-20 mA membawa nilai proses dari transmitter diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: historian pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar historian") dan subbab berikutnya ("Penerapan historian pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan historian pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem katup kendali adalah elemen kendali akhir loop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan historian pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian studi kasus: historian pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan historian pada kasus nyata dalam studi kasus: historian pada sistem nyata</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — katup kendali adalah elemen kendali akhir loop. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: historian pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: historian pada sistem nyata diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: historian pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung historian") dan subbab berikutnya ("Batas keabsahan dan kegagalan model historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: historian pada sistem nyata dengan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada historian, kekeliruan khas pembaca adalah tertukar antara historian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian studi kasus: historian pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: historian pada sistem nyata</li>
    <li>Pokok kegagalan model historian pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: historian pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: historian pada sistem nyata yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: historian pada sistem nyata. Ruang subbab sebelumnya ("Penerapan historian pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan historian pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem katup kendali adalah elemen kendali akhir loop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian studi kasus: historian pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai historian dalam studi kasus: historian pada sistem nyata</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: historian pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: historian pada sistem nyata yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrator loop mensimulasikan transmitter saat troubleshooting diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: historian pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model historian") dan subbab berikutnya ("Pertanyaan terbuka terkait historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada historian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (katup kendali adalah elemen kendali akhir loop); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian studi kasus: historian pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait historian dalam studi kasus: historian pada sistem nyata</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; kerangka kerja terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: historian pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: historian pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai historian") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian studi kasus: historian pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: historian pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan historian dalam studi kasus: historian pada sistem nyata</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: historian pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: historian pada sistem nyata diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: historian pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: historian pada sistem nyata untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada PLC vs DCS". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: historian pada sistem nyata dengan pakem katup kendali adalah elemen kendali akhir loop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada historian, kekeliruan khas pembaca adalah tertukar antara historian dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Besaran dan hubungan kunci pada PLC vs DCS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar PLC vs DCS; Mekanisme PLC vs DCS langkah demi langkah; Pertanyaan terbuka terkait PLC vs DCS; Sejarah singkat pemahaman tentang PLC vs DCS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada PLC vs DCS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian besaran dan hubungan kunci pada PLC vs DCS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada PLC vs DCS</li>
    <li>Pokok hubungan dasar PLC vs DCS pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme PLC vs DCS langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC vs DCS meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada PLC vs DCS. Ke depan, hasilnya diteruskan ke "Mekanisme PLC vs DCS langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PLC vs DCS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (loop 4-20 mA membawa nilai proses dari transmitter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme PLC vs DCS langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian besaran dan hubungan kunci pada PLC vs DCS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC vs DCS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PLC vs DCS langkah demi langkah dalam besaran dan hubungan kunci pada PLC vs DCS</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada PLC vs DCS. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PLC vs DCS") dan subbab berikutnya ("Pertanyaan terbuka terkait PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC vs DCS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada PLC vs DCS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem katup kendali adalah elemen kendali akhir loop, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian besaran dan hubungan kunci pada PLC vs DCS. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada PLC vs DCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PLC vs DCS dalam besaran dan hubungan kunci pada PLC vs DCS</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dimensi hitung terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada PLC vs DCS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada PLC vs DCS. Ruang subbab sebelumnya ("Mekanisme PLC vs DCS langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PLC vs DCS langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian besaran dan hubungan kunci pada PLC vs DCS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC vs DCS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PLC vs DCS dalam besaran dan hubungan kunci pada PLC vs DCS</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada PLC vs DCS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada PLC vs DCS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PLC vs DCS") dan subbab berikutnya ("Sintesis sementara mengenai PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian besaran dan hubungan kunci pada PLC vs DCS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PLC vs DCS dalam besaran dan hubungan kunci pada PLC vs DCS</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada PLC vs DCS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada PLC vs DCS. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada PLC vs DCS untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami DCS (distributed control system)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan pendekatan dalam memahami DCS (distributed control system)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian DCS (distributed control system) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DCS (distributed control system); Batas keabsahan dan kegagalan model DCS (distributed control system); Teknik pengukuran yang terkait dengan DCS (distributed control system). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami DCS (distributed control system) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DCS (distributed control system) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DCS (distributed control system). Pada akhir subbab, pembaca sanggup membedakan DCS (distributed control system) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami DCS (distributed control system).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DCS (distributed control system) dalam perbandingan pendekatan dalam memahami DCS (distributed control system)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; kerangka kerja terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DCS (distributed control system) sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Unsur istilah yang menyusunnya (DCS (distributed control system)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami DCS (distributed control system) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DCS (distributed control system) diringkas oleh pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DCS (distributed control system) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DCS (distributed control system) dari awal sampai akhir: rumusan soal, penerapan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig pada DCS (distributed control system), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DCS (distributed control system) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DCS (distributed control system) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami DCS (distributed control system) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DCS (distributed control system) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami DCS (distributed control system). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DCS (distributed control system) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DCS (distributed control system). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DCS (distributed control system) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami DCS (distributed control system)</li>
    <li>Pokok hubungan dasar DCS (distributed control system) pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DCS (distributed control system), dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Pembaca dikenalkan pada kosakata pokoknya — DCS (distributed control system) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DCS (distributed control system), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DCS (distributed control system).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DCS (distributed control system), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami DCS (distributed control system) yang memuat DCS (distributed control system): diketahui dan ditanyakan ditulis lebih dulu, pakem loop 4-20 mA membawa nilai proses dari transmitter diterapkan pada DCS (distributed control system) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DCS (distributed control system) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DCS (distributed control system), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DCS (distributed control system). Ruang subbab sebelumnya ("Pengertian DCS (distributed control system) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DCS (distributed control system) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DCS (distributed control system) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kalibrator loop mensimulasikan transmitter saat troubleshooting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DCS (distributed control system). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DCS (distributed control system) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami DCS (distributed control system)</li>
    <li>Pokok kegagalan model DCS (distributed control system) pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DCS (distributed control system) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — DCS (distributed control system) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DCS (distributed control system), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DCS (distributed control system) bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DCS (distributed control system) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami DCS (distributed control system) diambil kasus yang memuat DCS (distributed control system), lalu DCS (distributed control system) dikerjakan mengikuti pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DCS (distributed control system) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DCS (distributed control system) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DCS (distributed control system). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DCS (distributed control system)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DCS (distributed control system)" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami DCS (distributed control system) dengan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DCS (distributed control system). Pada akhir subbab, pembaca sanggup membedakan DCS (distributed control system) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami DCS (distributed control system).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DCS (distributed control system) dalam perbandingan pendekatan dalam memahami DCS (distributed control system)</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DCS (distributed control system), dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Pembaca dikenalkan pada kosakata pokoknya — DCS (distributed control system) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DCS (distributed control system), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DCS (distributed control system).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DCS (distributed control system), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami DCS (distributed control system) yang memuat DCS (distributed control system): diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA diterapkan pada DCS (distributed control system) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DCS (distributed control system) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DCS (distributed control system), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami DCS (distributed control system) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DCS (distributed control system)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model DCS (distributed control system)" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem loop 4-20 mA membawa nilai proses dari transmitter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DCS (distributed control system) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (konverter I/P mengubah 4-20 mA menjadi 3-15 psig); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DCS (distributed control system). Pada akhir subbab, pembaca sanggup membedakan DCS (distributed control system) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami DCS (distributed control system).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DCS (distributed control system) dalam perbandingan pendekatan dalam memahami DCS (distributed control system)</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DCS (distributed control system) sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — DCS (distributed control system) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami DCS (distributed control system). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DCS (distributed control system) diringkas oleh pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DCS (distributed control system) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DCS (distributed control system) dari awal sampai akhir: rumusan soal, penerapan pakem loop 4-20 mA membawa nilai proses dari transmitter pada DCS (distributed control system), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DCS (distributed control system) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DCS (distributed control system) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami DCS (distributed control system). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan DCS (distributed control system)") dan subbab berikutnya ("Sintesis sementara mengenai DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan DCS (distributed control system)" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DCS (distributed control system) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DCS (distributed control system). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DCS (distributed control system) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DCS (distributed control system) dalam perbandingan pendekatan dalam memahami DCS (distributed control system)</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DCS (distributed control system) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Pembaca dikenalkan pada kosakata pokoknya — DCS (distributed control system) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DCS (distributed control system), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DCS (distributed control system) bertumpu pada pakem kelompok ini: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DCS (distributed control system) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami DCS (distributed control system) diambil kasus yang memuat DCS (distributed control system), lalu DCS (distributed control system) dikerjakan mengikuti pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DCS (distributed control system) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DCS (distributed control system) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami DCS (distributed control system) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam DCS (distributed control system)" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami DCS (distributed control system) untuk dipakai pada bab berikutnya, "Studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami DCS (distributed control system) dengan pakem loop 4-20 mA membawa nilai proses dari transmitter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian SCADA (supervisory control and data acquisition) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SCADA (supervisory control and data acquisition); Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition); Penerapan SCADA (supervisory control and data acquisition) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SCADA (supervisory control and data acquisition) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SCADA (supervisory control and data acquisition) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SCADA (supervisory control and data acquisition) dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SCADA (supervisory control and data acquisition) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Pembaca dikenalkan pada kosakata pokoknya — SCADA (supervisory control and data acquisition) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SCADA (supervisory control and data acquisition) bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SCADA (supervisory control and data acquisition) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata diambil kasus yang memuat SCADA (supervisory control and data acquisition), lalu SCADA (supervisory control and data acquisition) dikerjakan mengikuti pakem katup kendali adalah elemen kendali akhir loop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SCADA (supervisory control and data acquisition) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SCADA (supervisory control and data acquisition) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SCADA (supervisory control and data acquisition) meletakkan bekal bagi seluruh rangkaian studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata dengan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SCADA (supervisory control and data acquisition) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata</li>
    <li>Pokok hubungan dasar SCADA (supervisory control and data acquisition) pada subbab ini</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SCADA (supervisory control and data acquisition) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (SCADA (supervisory control and data acquisition)) diurai lebih dulu, sebab kekeliruan pada studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SCADA (supervisory control and data acquisition) bertumpu pada pakem kelompok ini: katup kendali adalah elemen kendali akhir loop. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SCADA (supervisory control and data acquisition) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata diambil kasus yang memuat SCADA (supervisory control and data acquisition), lalu SCADA (supervisory control and data acquisition) dikerjakan mengikuti pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SCADA (supervisory control and data acquisition) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SCADA (supervisory control and data acquisition) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian SCADA (supervisory control and data acquisition) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SCADA (supervisory control and data acquisition) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata dengan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SCADA (supervisory control and data acquisition), kekeliruan khas pembaca adalah tertukar antara SCADA (supervisory control and data acquisition) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SCADA (supervisory control and data acquisition) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SCADA (supervisory control and data acquisition) pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SCADA (supervisory control and data acquisition) sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Istilah penyusunnya — SCADA (supervisory control and data acquisition) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SCADA (supervisory control and data acquisition) diringkas oleh pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SCADA (supervisory control and data acquisition) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SCADA (supervisory control and data acquisition) dari awal sampai akhir: rumusan soal, penerapan pakem katup kendali adalah elemen kendali akhir loop pada SCADA (supervisory control and data acquisition), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SCADA (supervisory control and data acquisition) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SCADA (supervisory control and data acquisition) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SCADA (supervisory control and data acquisition)") dan subbab berikutnya ("Penerapan SCADA (supervisory control and data acquisition) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SCADA (supervisory control and data acquisition)" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SCADA (supervisory control and data acquisition) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SCADA (supervisory control and data acquisition) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan SCADA (supervisory control and data acquisition) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SCADA (supervisory control and data acquisition) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SCADA (supervisory control and data acquisition) pada kasus nyata dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SCADA (supervisory control and data acquisition) sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — SCADA (supervisory control and data acquisition) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SCADA (supervisory control and data acquisition) diringkas oleh pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SCADA (supervisory control and data acquisition) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SCADA (supervisory control and data acquisition) dari awal sampai akhir: rumusan soal, penerapan pakem katup kendali adalah elemen kendali akhir loop pada SCADA (supervisory control and data acquisition), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SCADA (supervisory control and data acquisition) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SCADA (supervisory control and data acquisition) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SCADA (supervisory control and data acquisition) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SCADA (supervisory control and data acquisition) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SCADA (supervisory control and data acquisition) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata</li>
    <li>Pokok kegagalan model SCADA (supervisory control and data acquisition) pada subbab ini</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SCADA (supervisory control and data acquisition) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — HART menumpangkan FSK 1200 baud di atas 4-20 mA. Unsur istilah yang menyusunnya (SCADA (supervisory control and data acquisition)) diurai lebih dulu, sebab kekeliruan pada studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SCADA (supervisory control and data acquisition) bertumpu pada pakem kelompok ini: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SCADA (supervisory control and data acquisition) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata diambil kasus yang memuat SCADA (supervisory control and data acquisition), lalu SCADA (supervisory control and data acquisition) dikerjakan mengikuti pakem katup kendali adalah elemen kendali akhir loop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SCADA (supervisory control and data acquisition) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SCADA (supervisory control and data acquisition) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan SCADA (supervisory control and data acquisition) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SCADA (supervisory control and data acquisition) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata dengan pakem loop 4-20 mA membawa nilai proses dari transmitter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SCADA (supervisory control and data acquisition) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition) dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SCADA (supervisory control and data acquisition), dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Pembaca dikenalkan pada kosakata pokoknya — SCADA (supervisory control and data acquisition) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SCADA (supervisory control and data acquisition).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SCADA (supervisory control and data acquisition), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata yang memuat SCADA (supervisory control and data acquisition): diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA diterapkan pada SCADA (supervisory control and data acquisition) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SCADA (supervisory control and data acquisition) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SCADA (supervisory control and data acquisition), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: SCADA (supervisory control and data acquisition) pada sistem nyata untuk dipakai pada bab berikutnya, "Model teoretis untuk historian". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem loop 4-20 mA membawa nilai proses dari transmitter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Model teoretis untuk historian</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui penerapan historian pada kasus nyata; Batas keabsahan dan kegagalan model historian; Salah tafsir yang lazim mengenai historian; Sejarah singkat pemahaman tentang historian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk historian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan historian pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian model teoretis untuk historian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil historian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan historian pada kasus nyata dalam model teoretis untuk historian</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk historian. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, historian meletakkan bekal bagi seluruh rangkaian model teoretis untuk historian. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian model teoretis untuk historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk historian</li>
    <li>Pokok kegagalan model historian pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: kalibrator loop mensimulasikan transmitter saat troubleshooting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk historian. Ruang subbab sebelumnya ("Penerapan historian pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan historian pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk historian dengan pakem katup kendali adalah elemen kendali akhir loop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian model teoretis untuk historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai historian dalam model teoretis untuk historian</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti historian sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — historian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk historian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur historian diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi historian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus historian dari awal sampai akhir: rumusan soal, penerapan pakem katup kendali adalah elemen kendali akhir loop pada historian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data historian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang historian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk historian. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model historian") dan subbab berikutnya ("Sejarah singkat pemahaman tentang historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil historian sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada historian rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk historian. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian model teoretis untuk historian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok historian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang historian dalam model teoretis untuk historian</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — historian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk historian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem kalibrator loop mensimulasikan transmitter saat troubleshooting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk historian. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai historian") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk historian dengan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian model teoretis untuk historian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai historian — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam historian dalam model teoretis untuk historian</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: historian dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — katup kendali adalah elemen kendali akhir loop. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada historian bertumpu pada pakem kelompok ini: kalibrator loop mensimulasikan transmitter saat troubleshooting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal historian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk historian diambil kasus yang memuat historian, lalu historian dikerjakan mengikuti pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data historian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga historian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk historian. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang historian") dan subbab berikutnya ("Sintesis sementara mengenai historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai historian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk historian dengan pakem loop 4-20 mA membawa nilai proses dari transmitter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan historian secara tepat dalam rangkaian model teoretis untuk historian. Pada akhir subbab, pembaca sanggup membedakan historian dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk historian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai historian dalam model teoretis untuk historian</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah historian, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (historian) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk historian umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks historian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada historian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk historian yang memuat historian: diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrator loop mensimulasikan transmitter saat troubleshooting diterapkan pada historian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada historian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada historian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk historian. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam historian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam historian" sebagai bekal masuk; tanpa bekal itu, historian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk historian untuk dipakai pada bab berikutnya, "Model teoretis untuk DCS (distributed control system)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk DCS (distributed control system)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar DCS (distributed control system); Penerapan DCS (distributed control system) pada kasus nyata; Pertanyaan terbuka terkait DCS (distributed control system); Sejarah singkat pemahaman tentang DCS (distributed control system). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk DCS (distributed control system) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian model teoretis untuk DCS (distributed control system). Pada akhir subbab, pembaca sanggup membedakan DCS (distributed control system) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk DCS (distributed control system).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk DCS (distributed control system)</li>
    <li>Pokok hubungan dasar DCS (distributed control system) pada subbab ini</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DCS (distributed control system) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — katup kendali adalah elemen kendali akhir loop. Unsur istilah yang menyusunnya (DCS (distributed control system)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk DCS (distributed control system) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DCS (distributed control system) bertumpu pada pakem kelompok ini: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DCS (distributed control system) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk DCS (distributed control system) diambil kasus yang memuat DCS (distributed control system), lalu DCS (distributed control system) dikerjakan mengikuti pakem kalibrator loop mensimulasikan transmitter saat troubleshooting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DCS (distributed control system) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DCS (distributed control system) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk DCS (distributed control system) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan DCS (distributed control system) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DCS (distributed control system) meletakkan bekal bagi seluruh rangkaian model teoretis untuk DCS (distributed control system). Ke depan, hasilnya diteruskan ke "Penerapan DCS (distributed control system) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk DCS (distributed control system) dengan pakem loop 4-20 mA membawa nilai proses dari transmitter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DCS (distributed control system), kekeliruan khas pembaca adalah tertukar antara DCS (distributed control system) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan DCS (distributed control system) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian model teoretis untuk DCS (distributed control system). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DCS (distributed control system) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DCS (distributed control system) pada kasus nyata dalam model teoretis untuk DCS (distributed control system)</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DCS (distributed control system) sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — DCS (distributed control system) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk DCS (distributed control system). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DCS (distributed control system) diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DCS (distributed control system) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DCS (distributed control system) dari awal sampai akhir: rumusan soal, penerapan pakem katup kendali adalah elemen kendali akhir loop pada DCS (distributed control system), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DCS (distributed control system) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DCS (distributed control system) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk DCS (distributed control system). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DCS (distributed control system)") dan subbab berikutnya ("Pertanyaan terbuka terkait DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DCS (distributed control system)" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DCS (distributed control system) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DCS (distributed control system) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk DCS (distributed control system). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian model teoretis untuk DCS (distributed control system). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DCS (distributed control system) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DCS (distributed control system) dalam model teoretis untuk DCS (distributed control system)</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DCS (distributed control system), dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Istilah penyusunnya — DCS (distributed control system) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk DCS (distributed control system). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DCS (distributed control system).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DCS (distributed control system), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk DCS (distributed control system) yang memuat DCS (distributed control system): diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrator loop mensimulasikan transmitter saat troubleshooting diterapkan pada DCS (distributed control system) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DCS (distributed control system) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DCS (distributed control system), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk DCS (distributed control system). Ruang subbab sebelumnya ("Penerapan DCS (distributed control system) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DCS (distributed control system) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian model teoretis untuk DCS (distributed control system). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DCS (distributed control system) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DCS (distributed control system) dalam model teoretis untuk DCS (distributed control system)</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DCS (distributed control system) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Pembaca dikenalkan pada kosakata pokoknya — DCS (distributed control system) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk DCS (distributed control system), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DCS (distributed control system) bertumpu pada pakem kelompok ini: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DCS (distributed control system) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk DCS (distributed control system) diambil kasus yang memuat DCS (distributed control system), lalu DCS (distributed control system) dikerjakan mengikuti pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DCS (distributed control system) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DCS (distributed control system) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk DCS (distributed control system). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DCS (distributed control system)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DCS (distributed control system)" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk DCS (distributed control system) dengan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian model teoretis untuk DCS (distributed control system). Pada akhir subbab, pembaca sanggup membedakan DCS (distributed control system) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk DCS (distributed control system).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DCS (distributed control system) dalam model teoretis untuk DCS (distributed control system)</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DCS (distributed control system) sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — DCS (distributed control system) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk DCS (distributed control system), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DCS (distributed control system) diringkas oleh pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DCS (distributed control system) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DCS (distributed control system) dari awal sampai akhir: rumusan soal, penerapan pakem loop 4-20 mA membawa nilai proses dari transmitter pada DCS (distributed control system), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DCS (distributed control system) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DCS (distributed control system) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DCS (distributed control system). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DCS (distributed control system)") dan subbab berikutnya ("Sintesis sementara mengenai DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DCS (distributed control system)" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai DCS (distributed control system)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem katup kendali adalah elemen kendali akhir loop; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DCS (distributed control system) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DCS (distributed control system) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk DCS (distributed control system). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai DCS (distributed control system)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DCS (distributed control system) secara tepat dalam rangkaian model teoretis untuk DCS (distributed control system). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DCS (distributed control system) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DCS (distributed control system) dalam model teoretis untuk DCS (distributed control system)</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DCS (distributed control system) sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — DCS (distributed control system) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk DCS (distributed control system), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DCS (distributed control system) diringkas oleh pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DCS (distributed control system) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DCS (distributed control system) dari awal sampai akhir: rumusan soal, penerapan pakem katup kendali adalah elemen kendali akhir loop pada DCS (distributed control system), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DCS (distributed control system) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DCS (distributed control system) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk DCS (distributed control system) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan DCS (distributed control system)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan DCS (distributed control system)" sebagai bekal masuk; tanpa bekal itu, DCS (distributed control system) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk DCS (distributed control system) untuk dipakai pada bab berikutnya, "Pendalaman: PLC vs DCS". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem loop 4-20 mA membawa nilai proses dari transmitter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DCS (distributed control system) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: PLC vs DCS</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar PLC vs DCS; Bukti, data, dan contoh pendukung PLC vs DCS; Batas keabsahan dan kegagalan model PLC vs DCS; Pertanyaan terbuka terkait PLC vs DCS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: PLC vs DCS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pendalaman: PLC vs DCS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC vs DCS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: PLC vs DCS</li>
    <li>Pokok hubungan dasar PLC vs DCS pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC vs DCS dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: PLC vs DCS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC vs DCS bertumpu pada pakem kelompok ini: kalibrator loop mensimulasikan transmitter saat troubleshooting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC vs DCS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: PLC vs DCS diambil kasus yang memuat PLC vs DCS, lalu PLC vs DCS dikerjakan mengikuti pakem katup kendali adalah elemen kendali akhir loop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC vs DCS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC vs DCS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: PLC vs DCS. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC vs DCS meletakkan bekal bagi seluruh rangkaian pendalaman: PLC vs DCS. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: PLC vs DCS dengan pakem loop 4-20 mA membawa nilai proses dari transmitter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PLC vs DCS, kekeliruan khas pembaca adalah tertukar antara PLC vs DCS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pendalaman: PLC vs DCS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: PLC vs DCS</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PLC vs DCS pada subbab ini</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem loop 4-20 mA membawa nilai proses dari transmitter diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: PLC vs DCS. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PLC vs DCS") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrator loop mensimulasikan transmitter saat troubleshooting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pendalaman: PLC vs DCS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: PLC vs DCS</li>
    <li>Pokok kegagalan model PLC vs DCS pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC vs DCS dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Unsur istilah yang menyusunnya (PLC vs DCS) diurai lebih dulu, sebab kekeliruan pada pendalaman: PLC vs DCS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC vs DCS bertumpu pada pakem kelompok ini: kalibrator loop mensimulasikan transmitter saat troubleshooting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC vs DCS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: PLC vs DCS diambil kasus yang memuat PLC vs DCS, lalu PLC vs DCS dikerjakan mengikuti pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC vs DCS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC vs DCS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: PLC vs DCS. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PLC vs DCS") dan subbab berikutnya ("Pertanyaan terbuka terkait PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: PLC vs DCS dengan pakem katup kendali adalah elemen kendali akhir loop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pendalaman: PLC vs DCS. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: PLC vs DCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PLC vs DCS dalam pendalaman: PLC vs DCS</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Unsur istilah yang menyusunnya (PLC vs DCS) diurai lebih dulu, sebab kekeliruan pada pendalaman: PLC vs DCS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: PLC vs DCS. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PLC vs DCS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kalibrator loop mensimulasikan transmitter saat troubleshooting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian pendalaman: PLC vs DCS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PLC vs DCS dalam pendalaman: PLC vs DCS</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC vs DCS, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: PLC vs DCS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC vs DCS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC vs DCS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: PLC vs DCS yang memuat PLC vs DCS: diketahui dan ditanyakan ditulis lebih dulu, pakem katup kendali adalah elemen kendali akhir loop diterapkan pada PLC vs DCS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC vs DCS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC vs DCS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: PLC vs DCS. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: PLC vs DCS untuk dipakai pada bab berikutnya, "Studi kasus: PLC vs DCS pada sistem nyata". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrator loop mensimulasikan transmitter saat troubleshooting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PLC vs DCS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HART menumpangkan FSK 1200 baud di atas 4-20 mA); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus: PLC vs DCS pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian PLC vs DCS dan kedudukannya dalam bab ini; Penerapan PLC vs DCS pada kasus nyata; Batas keabsahan dan kegagalan model PLC vs DCS; Sejarah singkat pemahaman tentang PLC vs DCS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: PLC vs DCS pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PLC vs DCS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian studi kasus: PLC vs DCS pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PLC vs DCS dalam studi kasus: PLC vs DCS pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Pembaca dikenalkan pada kosakata pokoknya — PLC vs DCS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: PLC vs DCS pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrator loop mensimulasikan transmitter saat troubleshooting pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PLC vs DCS pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan PLC vs DCS pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC vs DCS meletakkan bekal bagi seluruh rangkaian studi kasus: PLC vs DCS pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan PLC vs DCS pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan PLC vs DCS pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian studi kasus: PLC vs DCS pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PLC vs DCS pada kasus nyata dalam studi kasus: PLC vs DCS pada sistem nyata</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PLC vs DCS pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PLC vs DCS pada sistem nyata. Ruang subbab sebelumnya ("Pengertian PLC vs DCS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PLC vs DCS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem loop 4-20 mA membawa nilai proses dari transmitter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC vs DCS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: PLC vs DCS pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem katup kendali adalah elemen kendali akhir loop, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian studi kasus: PLC vs DCS pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC vs DCS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: PLC vs DCS pada sistem nyata</li>
    <li>Pokok kegagalan model PLC vs DCS pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PLC vs DCS pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PLC vs DCS pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan PLC vs DCS pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PLC vs DCS pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian studi kasus: PLC vs DCS pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC vs DCS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PLC vs DCS dalam studi kasus: PLC vs DCS pada sistem nyata</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PLC vs DCS pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem loop 4-20 mA membawa nilai proses dari transmitter pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PLC vs DCS pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PLC vs DCS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian studi kasus: PLC vs DCS pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC vs DCS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PLC vs DCS dalam studi kasus: PLC vs DCS pada sistem nyata</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: loop 4-20 mA membawa nilai proses dari transmitter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC vs DCS dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PLC vs DCS pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC vs DCS bertumpu pada pakem kelompok ini: kalibrator loop mensimulasikan transmitter saat troubleshooting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC vs DCS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: PLC vs DCS pada sistem nyata diambil kasus yang memuat PLC vs DCS, lalu PLC vs DCS dikerjakan mengikuti pakem katup kendali adalah elemen kendali akhir loop sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC vs DCS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC vs DCS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PLC vs DCS pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PLC vs DCS") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PLC vs DCS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: PLC vs DCS pada sistem nyata dengan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PLC vs DCS, kekeliruan khas pembaca adalah tertukar antara PLC vs DCS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam PLC vs DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC vs DCS secara tepat dalam rangkaian studi kasus: PLC vs DCS pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan PLC vs DCS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: PLC vs DCS pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PLC vs DCS dalam studi kasus: PLC vs DCS pada sistem nyata</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC vs DCS sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Istilah penyusunnya — PLC vs DCS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PLC vs DCS pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC vs DCS diringkas oleh pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC vs DCS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC vs DCS dari awal sampai akhir: rumusan soal, penerapan pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig pada PLC vs DCS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC vs DCS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC vs DCS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PLC vs DCS pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PLC vs DCS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PLC vs DCS" sebagai bekal masuk; tanpa bekal itu, PLC vs DCS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: PLC vs DCS pada sistem nyata untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem loop 4-20 mA membawa nilai proses dari transmitter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC vs DCS sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian SCADA (supervisory control and data acquisition) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition); Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition); Salah tafsir yang lazim mengenai SCADA (supervisory control and data acquisition). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SCADA (supervisory control and data acquisition) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SCADA (supervisory control and data acquisition) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SCADA (supervisory control and data acquisition) dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SCADA (supervisory control and data acquisition), dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Unsur istilah yang menyusunnya (SCADA (supervisory control and data acquisition)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SCADA (supervisory control and data acquisition).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SCADA (supervisory control and data acquisition), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) yang memuat SCADA (supervisory control and data acquisition): diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrator loop mensimulasikan transmitter saat troubleshooting diterapkan pada SCADA (supervisory control and data acquisition) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SCADA (supervisory control and data acquisition) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SCADA (supervisory control and data acquisition), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SCADA (supervisory control and data acquisition) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem loop 4-20 mA membawa nilai proses dari transmitter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SCADA (supervisory control and data acquisition) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SCADA (supervisory control and data acquisition) pada subbab ini</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SCADA (supervisory control and data acquisition), dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: loop 4-20 mA membawa nilai proses dari transmitter. Pembaca dikenalkan pada kosakata pokoknya — SCADA (supervisory control and data acquisition) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: katup kendali adalah elemen kendali akhir loop. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SCADA (supervisory control and data acquisition).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SCADA (supervisory control and data acquisition), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) yang memuat SCADA (supervisory control and data acquisition): diketahui dan ditanyakan ditulis lebih dulu, pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA diterapkan pada SCADA (supervisory control and data acquisition) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SCADA (supervisory control and data acquisition) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SCADA (supervisory control and data acquisition), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian SCADA (supervisory control and data acquisition) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SCADA (supervisory control and data acquisition) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrator loop mensimulasikan transmitter saat troubleshooting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SCADA (supervisory control and data acquisition) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)</li>
    <li>Pokok kegagalan model SCADA (supervisory control and data acquisition) pada subbab ini</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SCADA (supervisory control and data acquisition), dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Unsur istilah yang menyusunnya (SCADA (supervisory control and data acquisition)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kalibrator loop mensimulasikan transmitter saat troubleshooting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SCADA (supervisory control and data acquisition).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SCADA (supervisory control and data acquisition), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) yang memuat SCADA (supervisory control and data acquisition): diketahui dan ditanyakan ditulis lebih dulu, pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA diterapkan pada SCADA (supervisory control and data acquisition) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SCADA (supervisory control and data acquisition) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SCADA (supervisory control and data acquisition), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SCADA (supervisory control and data acquisition)" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem loop 4-20 mA membawa nilai proses dari transmitter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SCADA (supervisory control and data acquisition) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SCADA (supervisory control and data acquisition) dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SCADA (supervisory control and data acquisition) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — SCADA (supervisory control and data acquisition) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SCADA (supervisory control and data acquisition) bertumpu pada pakem kelompok ini: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SCADA (supervisory control and data acquisition) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) diambil kasus yang memuat SCADA (supervisory control and data acquisition), lalu SCADA (supervisory control and data acquisition) dikerjakan mengikuti pakem kalibrator loop mensimulasikan transmitter saat troubleshooting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SCADA (supervisory control and data acquisition) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SCADA (supervisory control and data acquisition) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)") dan subbab berikutnya ("Pertanyaan terbuka terkait SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SCADA (supervisory control and data acquisition)" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) dengan pakem katup kendali adalah elemen kendali akhir loop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SCADA (supervisory control and data acquisition), kekeliruan khas pembaca adalah tertukar antara SCADA (supervisory control and data acquisition) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Pada akhir subbab, pembaca sanggup membedakan SCADA (supervisory control and data acquisition) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SCADA (supervisory control and data acquisition) dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)</li>
    <li>Kerangka: HART menumpangkan FSK 1200 baud di atas 4-20 mA; kerangka kerja terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SCADA (supervisory control and data acquisition) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Pembaca dikenalkan pada kosakata pokoknya — SCADA (supervisory control and data acquisition) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SCADA (supervisory control and data acquisition) bertumpu pada pakem kelompok ini: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SCADA (supervisory control and data acquisition) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) diambil kasus yang memuat SCADA (supervisory control and data acquisition), lalu SCADA (supervisory control and data acquisition) dikerjakan mengikuti pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SCADA (supervisory control and data acquisition) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SCADA (supervisory control and data acquisition) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SCADA (supervisory control and data acquisition)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SCADA (supervisory control and data acquisition)" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) dengan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Pada akhir subbab, pembaca sanggup membedakan SCADA (supervisory control and data acquisition) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition) dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; dimensi hitung terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SCADA (supervisory control and data acquisition) dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — loop 4-20 mA membawa nilai proses dari transmitter. Istilah penyusunnya — SCADA (supervisory control and data acquisition) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SCADA (supervisory control and data acquisition) bertumpu pada pakem kelompok ini: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SCADA (supervisory control and data acquisition) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) diambil kasus yang memuat SCADA (supervisory control and data acquisition), lalu SCADA (supervisory control and data acquisition) dikerjakan mengikuti pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SCADA (supervisory control and data acquisition) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SCADA (supervisory control and data acquisition) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SCADA (supervisory control and data acquisition)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SCADA (supervisory control and data acquisition)" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SCADA (supervisory control and data acquisition)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) dengan pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan SCADA (supervisory control and data acquisition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SCADA (supervisory control and data acquisition) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SCADA (supervisory control and data acquisition) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SCADA (supervisory control and data acquisition) dalam perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition)</li>
    <li>Kerangka: kalibrator loop mensimulasikan transmitter saat troubleshooting; kerangka kerja terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SCADA (supervisory control and data acquisition), dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Unsur istilah yang menyusunnya (SCADA (supervisory control and data acquisition)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SCADA (supervisory control and data acquisition).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SCADA (supervisory control and data acquisition), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) yang memuat SCADA (supervisory control and data acquisition): diketahui dan ditanyakan ditulis lebih dulu, pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA diterapkan pada SCADA (supervisory control and data acquisition) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SCADA (supervisory control and data acquisition) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SCADA (supervisory control and data acquisition), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SCADA (supervisory control and data acquisition)" sebagai bekal masuk; tanpa bekal itu, SCADA (supervisory control and data acquisition) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami SCADA (supervisory control and data acquisition) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem katup kendali adalah elemen kendali akhir loop dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SCADA (supervisory control and data acquisition) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (konverter I/P mengubah 4-20 mA menjadi 3-15 psig); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DCS dan SCADA: Arsitektur dan Aplikasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Instrumentasi Proses dan Katup Kendali). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA; dimensi hitung terkait: katup kendali adalah elemen kendali akhir loop</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrator loop mensimulasikan transmitter saat troubleshooting. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi dengan pakem katup kendali adalah elemen kendali akhir loop; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; kerangka kerja terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Instrumentasi Proses dan Katup Kendali: kalibrator loop mensimulasikan transmitter saat troubleshooting. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem katup kendali adalah elemen kendali akhir loop pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: kalibrator loop mensimulasikan transmitter saat troubleshooting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: katup kendali adalah elemen kendali akhir loop. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (loop 4-20 mA membawa nilai proses dari transmitter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: katup kendali adalah elemen kendali akhir loop; dimensi hitung terkait: konverter I/P mengubah 4-20 mA menjadi 3-15 psig</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Instrumentasi Proses dan Katup Kendali: HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: loop 4-20 mA membawa nilai proses dari transmitter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kalibrator loop mensimulasikan transmitter saat troubleshooting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (loop 4-20 mA membawa nilai proses dari transmitter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: loop 4-20 mA membawa nilai proses dari transmitter; dimensi hitung terkait: kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: loop 4-20 mA membawa nilai proses dari transmitter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem konverter I/P mengubah 4-20 mA menjadi 3-15 psig sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi dengan pakem HART menumpangkan FSK 1200 baud di atas 4-20 mA; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: konverter I/P mengubah 4-20 mA menjadi 3-15 psig; kerangka kerja terkait: HART menumpangkan FSK 1200 baud di atas 4-20 mA</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Instrumentasi Proses dan Katup Kendali — HART menumpangkan FSK 1200 baud di atas 4-20 mA. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: konverter I/P mengubah 4-20 mA menjadi 3-15 psig. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kalibrasi bukaan katup pada 4, 8, 12, 16, 20 mA sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Instrumentasi Proses dan Katup Kendali. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: DCS dan SCADA: Arsitektur dan Aplikasi dengan pakem loop 4-20 mA membawa nilai proses dari transmitter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
