<h1>Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — serta karakteristiknya: rentang, hidup nol, deteksi kabel putus secara fungsional; resolusi ADC/DAC (12/16-bit) secara fungsional; penskalaan PV ↔ engineering units dan fault handling di level PLC (indikator wire-break). Rantai pengukuran, pengkondisian sinyal, dan teori sampling (Nyquist) dibahas di Buku 44 (Kontrol Mekatronika dan Robotika). Fungsi PID di PLC — bentuk P–PI–PID, parameter gain/reset/derivative secara prosedural, pemantauan dan bumpless transfer ringkas — hanya pada tingkat pemrosesan di PLC; teori kendali, penalaan PID mendalam, dan struktur kaskade ada di rumpun Teori Sistem Kendali. TIDAK membahas rantai pengukuran dan akuisisi data (milik Buku 44 (Kontrol Mekatronika dan Robotika)), tidak membahas teori kendali proses penuh (milik rumpun Teori Sistem Kendali), tidak membahas DCS detail (milik Buku 21 (Kontrol Mekatronika dan Robotika)), dan tidak membahas analisis harmonik dan sinyal (milik bidang 01 MATEMATIKA)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC untuk dipakai pada bab berikutnya, "Studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah; Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok isyarat analog pada PLC — 4–20 mA (live-zero) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus isyarat analog pada PLC — 4–20 mA (live-zero) dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data isyarat analog pada PLC — 4–20 mA (live-zero) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — meletakkan bekal bagi seluruh rangkaian studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok isyarat analog pada PLC — 4–20 mA (live-zero) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ruang subbab sebelumnya ("Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok 0–10 V — langkah demi langkah pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok 0–10 V — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus isyarat analog pada PLC — 4–20 mA (live-zero) dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data isyarat analog pada PLC — 4–20 mA (live-zero) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok isyarat analog pada PLC — 4–20 mA (live-zero) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata diambil kasus yang memuat isyarat analog pada PLC — 4–20 mA (live-zero), lalu isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data isyarat analog pada PLC — 4–20 mA (live-zero) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan isyarat analog pada PLC — 4–20 mA (live-zero) dari 0–10 V — dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dalam studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada sistem nyata untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HMI menampilkan proses dan alarm; historian menyimpan data historis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah; Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok teori kendali tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok hubungan dasar teori kendali pada subbab ini</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab berikutnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, teori kendali, penalaan PID mendalam, dan struktur kaskade ada meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ke depan, hasilnya diteruskan ke "Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teori kendali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teori kendali dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, kekeliruan khas pembaca adalah tertukar antara teori kendali dan penalaan PID mendalam, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung teori kendali pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teori kendali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok kegagalan model teori kendali pada subbab ini</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait teori kendali dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada untuk dipakai pada bab berikutnya, "Bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level; Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level; Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level; Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penskalaan PV ↔ engineering units tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok kegagalan model penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penskalaan PV ↔ engineering units dan fault handling di level, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — penskalaan PV ↔ engineering units; fault handling di level — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penskalaan PV ↔ engineering units dan fault handling di level.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level yang memuat penskalaan PV ↔ engineering units: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada penskalaan PV ↔ engineering units dan fault handling di level baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penskalaan PV ↔ engineering units diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penskalaan PV ↔ engineering units dan fault handling di level meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penskalaan PV ↔ engineering units dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait penskalaan PV ↔ engineering units dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penskalaan PV ↔ engineering units dan fault handling di level dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (penskalaan PV ↔ engineering units; fault handling di level) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penskalaan PV ↔ engineering units dan fault handling di level bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penskalaan PV ↔ engineering units dan fault handling di level dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level diambil kasus yang memuat penskalaan PV ↔ engineering units, lalu penskalaan PV ↔ engineering units dan fault handling di level dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penskalaan PV ↔ engineering units dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penskalaan PV ↔ engineering units dan fault handling di level harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penskalaan PV ↔ engineering units — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penskalaan PV ↔ engineering units dan fault handling di level, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — penskalaan PV ↔ engineering units; fault handling di level — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penskalaan PV ↔ engineering units dan fault handling di level.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level yang memuat penskalaan PV ↔ engineering units: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada penskalaan PV ↔ engineering units dan fault handling di level baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penskalaan PV ↔ engineering units diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penskalaan PV ↔ engineering units — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penskalaan PV ↔ engineering units dan fault handling di level, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — penskalaan PV ↔ engineering units; fault handling di level — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penskalaan PV ↔ engineering units dan fault handling di level.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level yang memuat penskalaan PV ↔ engineering units: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada penskalaan PV ↔ engineering units dan fault handling di level baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penskalaan PV ↔ engineering units diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level. Pada akhir subbab, pembaca sanggup membedakan penskalaan PV ↔ engineering units dari fault handling di level dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai penskalaan PV ↔ engineering units dalam bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penskalaan PV ↔ engineering units dan fault handling di level, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — penskalaan PV ↔ engineering units; fault handling di level — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penskalaan PV ↔ engineering units dan fault handling di level.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level yang memuat penskalaan PV ↔ engineering units: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada penskalaan PV ↔ engineering units dan fault handling di level baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penskalaan PV ↔ engineering units diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai penskalaan PV ↔ engineering units dan fault handling di level untuk dipakai pada bab berikutnya, "Pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini; Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata; Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teori kendali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab berikutnya ("Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, teori kendali, penalaan PID mendalam, dan struktur kaskade ada meletakkan bekal bagi seluruh rangkaian pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ke depan, hasilnya diteruskan ke "Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai teori kendali dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: teori kendali, penalaan PID mendalam, dan struktur kaskade ada untuk dipakai pada bab berikutnya, "Resolusi ADC/DAC (12/16-bit) secara fungsional". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Resolusi ADC/DAC (12/16-bit) secara fungsional</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional; Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah; Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan resolusi ADC/DAC (12/16-bit) secara fungsional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian resolusi ADC/DAC (12/16-bit) secara fungsional. Pada akhir subbab, pembaca sanggup membedakan resolusi ADC/DAC (12/16-bit) secara fungsional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resolusi ADC/DAC (12/16-bit) secara fungsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — resolusi ADC/DAC (12/16-bit) secara fungsional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resolusi ADC/DAC (12/16-bit) secara fungsional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resolusi ADC/DAC (12/16-bit) secara fungsional meletakkan bekal bagi seluruh rangkaian resolusi ADC/DAC (12/16-bit) secara fungsional. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian resolusi ADC/DAC (12/16-bit) secara fungsional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi ADC/DAC (12/16-bit) secara fungsional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — resolusi ADC/DAC (12/16-bit) secara fungsional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam resolusi ADC/DAC (12/16-bit) secara fungsional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi ADC/DAC (12/16-bit) secara fungsional, kekeliruan khas pembaca adalah tertukar antara resolusi ADC/DAC (12/16-bit) secara fungsional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian resolusi ADC/DAC (12/16-bit) secara fungsional. Pada akhir subbab, pembaca sanggup membedakan resolusi ADC/DAC (12/16-bit) secara fungsional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resolusi ADC/DAC (12/16-bit) secara fungsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — resolusi ADC/DAC (12/16-bit) secara fungsional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resolusi ADC/DAC (12/16-bit) secara fungsional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi ADC/DAC (12/16-bit) secara fungsional, kekeliruan khas pembaca adalah tertukar antara resolusi ADC/DAC (12/16-bit) secara fungsional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian resolusi ADC/DAC (12/16-bit) secara fungsional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi ADC/DAC (12/16-bit) secara fungsional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (resolusi ADC/DAC (12/16-bit) secara fungsional) diurai lebih dulu, sebab kekeliruan pada resolusi ADC/DAC (12/16-bit) secara fungsional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme resolusi ADC/DAC (12/16-bit) secara fungsional langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian resolusi ADC/DAC (12/16-bit) secara fungsional. Pada akhir subbab, pembaca sanggup membedakan resolusi ADC/DAC (12/16-bit) secara fungsional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resolusi ADC/DAC (12/16-bit) secara fungsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional dalam resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resolusi ADC/DAC (12/16-bit) secara fungsional, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — resolusi ADC/DAC (12/16-bit) secara fungsional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resolusi ADC/DAC (12/16-bit) secara fungsional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resolusi ADC/DAC (12/16-bit) secara fungsional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang resolusi ADC/DAC (12/16-bit) secara fungsional yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada resolusi ADC/DAC (12/16-bit) secara fungsional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resolusi ADC/DAC (12/16-bit) secara fungsional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal resolusi ADC/DAC (12/16-bit) secara fungsional untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional; Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional; Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Pada akhir subbab, pembaca sanggup membedakan resolusi ADC/DAC (12/16-bit) secara fungsional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resolusi ADC/DAC (12/16-bit) secara fungsional, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — resolusi ADC/DAC (12/16-bit) secara fungsional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resolusi ADC/DAC (12/16-bit) secara fungsional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada resolusi ADC/DAC (12/16-bit) secara fungsional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resolusi ADC/DAC (12/16-bit) secara fungsional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resolusi ADC/DAC (12/16-bit) secara fungsional meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi ADC/DAC (12/16-bit) secara fungsional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — resolusi ADC/DAC (12/16-bit) secara fungsional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian resolusi ADC/DAC (12/16-bit) secara fungsional dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi ADC/DAC (12/16-bit) secara fungsional, kekeliruan khas pembaca adalah tertukar antara resolusi ADC/DAC (12/16-bit) secara fungsional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resolusi ADC/DAC (12/16-bit) secara fungsional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resolusi ADC/DAC (12/16-bit) secara fungsional, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (resolusi ADC/DAC (12/16-bit) secara fungsional) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resolusi ADC/DAC (12/16-bit) secara fungsional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada resolusi ADC/DAC (12/16-bit) secara fungsional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resolusi ADC/DAC (12/16-bit) secara fungsional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resolusi ADC/DAC (12/16-bit) secara fungsional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi ADC/DAC (12/16-bit) secara fungsional sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — resolusi ADC/DAC (12/16-bit) secara fungsional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi ADC/DAC (12/16-bit) secara fungsional diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi ADC/DAC (12/16-bit) secara fungsional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi ADC/DAC (12/16-bit) secara fungsional dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada resolusi ADC/DAC (12/16-bit) secara fungsional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi ADC/DAC (12/16-bit) secara fungsional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi ADC/DAC (12/16-bit) secara fungsional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi ADC/DAC (12/16-bit) secara fungsional sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Pada akhir subbab, pembaca sanggup membedakan resolusi ADC/DAC (12/16-bit) secara fungsional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — resolusi ADC/DAC (12/16-bit) secara fungsional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi ADC/DAC (12/16-bit) secara fungsional, kekeliruan khas pembaca adalah tertukar antara resolusi ADC/DAC (12/16-bit) secara fungsional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Pada akhir subbab, pembaca sanggup membedakan resolusi ADC/DAC (12/16-bit) secara fungsional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi ADC/DAC (12/16-bit) secara fungsional sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (resolusi ADC/DAC (12/16-bit) secara fungsional) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi ADC/DAC (12/16-bit) secara fungsional diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi ADC/DAC (12/16-bit) secara fungsional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi ADC/DAC (12/16-bit) secara fungsional dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada resolusi ADC/DAC (12/16-bit) secara fungsional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi ADC/DAC (12/16-bit) secara fungsional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi ADC/DAC (12/16-bit) secara fungsional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi ADC/DAC (12/16-bit) secara fungsional sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi ADC/DAC (12/16-bit) secara fungsional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional dalam parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resolusi ADC/DAC (12/16-bit) secara fungsional, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — resolusi ADC/DAC (12/16-bit) secara fungsional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resolusi ADC/DAC (12/16-bit) secara fungsional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada resolusi ADC/DAC (12/16-bit) secara fungsional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resolusi ADC/DAC (12/16-bit) secara fungsional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada resolusi ADC/DAC (12/16-bit) secara fungsional untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Pada akhir subbab, pembaca sanggup membedakan isyarat analog pada PLC — 4–20 mA (live-zero) dari 0–10 V — dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus isyarat analog pada PLC — 4–20 mA (live-zero) dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data isyarat analog pada PLC — 4–20 mA (live-zero) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab berikutnya ("Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok isyarat analog pada PLC — 4–20 mA (live-zero) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok isyarat analog pada PLC — 4–20 mA (live-zero) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus isyarat analog pada PLC — 4–20 mA (live-zero) dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data isyarat analog pada PLC — 4–20 mA (live-zero) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Sintesis sementara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — untuk dipakai pada bab berikutnya, "Studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok hubungan dasar teori kendali pada subbab ini</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, teori kendali, penalaan PID mendalam, dan struktur kaskade ada meletakkan bekal bagi seluruh rangkaian studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teori kendali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung teori kendali pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok kegagalan model teori kendali pada subbab ini</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok teori kendali tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai teori kendali dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait teori kendali dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teori kendali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan teori kendali dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, kekeliruan khas pembaca adalah tertukar antara teori kendali dan penalaan PID mendalam, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam teori kendali dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada sistem nyata untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional; Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional; Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional; Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi ADC/DAC (12/16-bit) secara fungsional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — resolusi ADC/DAC (12/16-bit) secara fungsional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, resolusi ADC/DAC (12/16-bit) secara fungsional meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi ADC/DAC (12/16-bit) secara fungsional, kekeliruan khas pembaca adalah tertukar antara resolusi ADC/DAC (12/16-bit) secara fungsional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok resolusi ADC/DAC (12/16-bit) secara fungsional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah resolusi ADC/DAC (12/16-bit) secara fungsional, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — resolusi ADC/DAC (12/16-bit) secara fungsional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks resolusi ADC/DAC (12/16-bit) secara fungsional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada resolusi ADC/DAC (12/16-bit) secara fungsional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada resolusi ADC/DAC (12/16-bit) secara fungsional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada resolusi ADC/DAC (12/16-bit) secara fungsional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resolusi ADC/DAC (12/16-bit) secara fungsional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti resolusi ADC/DAC (12/16-bit) secara fungsional sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — resolusi ADC/DAC (12/16-bit) secara fungsional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur resolusi ADC/DAC (12/16-bit) secara fungsional diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi resolusi ADC/DAC (12/16-bit) secara fungsional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus resolusi ADC/DAC (12/16-bit) secara fungsional dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada resolusi ADC/DAC (12/16-bit) secara fungsional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data resolusi ADC/DAC (12/16-bit) secara fungsional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang resolusi ADC/DAC (12/16-bit) secara fungsional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil resolusi ADC/DAC (12/16-bit) secara fungsional sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai resolusi ADC/DAC (12/16-bit) secara fungsional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (resolusi ADC/DAC (12/16-bit) secara fungsional) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam resolusi ADC/DAC (12/16-bit) secara fungsional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada resolusi ADC/DAC (12/16-bit) secara fungsional, kekeliruan khas pembaca adalah tertukar antara resolusi ADC/DAC (12/16-bit) secara fungsional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam resolusi ADC/DAC (12/16-bit) secara fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan resolusi ADC/DAC (12/16-bit) secara fungsional secara tepat dalam rangkaian besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil resolusi ADC/DAC (12/16-bit) secara fungsional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam resolusi ADC/DAC (12/16-bit) secara fungsional dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: resolusi ADC/DAC (12/16-bit) secara fungsional dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — resolusi ADC/DAC (12/16-bit) secara fungsional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada resolusi ADC/DAC (12/16-bit) secara fungsional bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal resolusi ADC/DAC (12/16-bit) secara fungsional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional diambil kasus yang memuat resolusi ADC/DAC (12/16-bit) secara fungsional, lalu resolusi ADC/DAC (12/16-bit) secara fungsional dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data resolusi ADC/DAC (12/16-bit) secara fungsional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga resolusi ADC/DAC (12/16-bit) secara fungsional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan resolusi ADC/DAC (12/16-bit) secara fungsional" sebagai bekal masuk; tanpa bekal itu, resolusi ADC/DAC (12/16-bit) secara fungsional kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada resolusi ADC/DAC (12/16-bit) secara fungsional dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini; Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah; Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata; Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab berikutnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, teori kendali, penalaan PID mendalam, dan struktur kaskade ada meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ke depan, hasilnya diteruskan ke "Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teori kendali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian teori kendali, penalaan PID mendalam, dan struktur kaskade ada dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada kasus nyata pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teori kendali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok teori kendali tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai teori kendali dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar teori kendali, penalaan PID mendalam, dan struktur kaskade ada untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level; Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah; Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level; Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penskalaan PV ↔ engineering units dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok hubungan dasar penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (penskalaan PV ↔ engineering units; fault handling di level) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab berikutnya ("Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penskalaan PV ↔ engineering units dan fault handling di level meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ke depan, hasilnya diteruskan ke "Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penskalaan PV ↔ engineering units dan fault handling di level rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penskalaan PV ↔ engineering units tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme penskalaan PV ↔ engineering units dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — penskalaan PV ↔ engineering units; fault handling di level — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penskalaan PV ↔ engineering units dan fault handling di level rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem siklus scan PLC: baca input, eksekusi logika, tulis output, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penskalaan PV ↔ engineering units dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (penskalaan PV ↔ engineering units; fault handling di level) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah") dan subbab berikutnya ("Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penskalaan PV ↔ engineering units tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan penskalaan PV ↔ engineering units dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada kasus nyata pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — penskalaan PV ↔ engineering units; fault handling di level — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penskalaan PV ↔ engineering units dan fault handling di level rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem siklus scan PLC: baca input, eksekusi logika, tulis output, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penskalaan PV ↔ engineering units tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok kegagalan model penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penskalaan PV ↔ engineering units dan fault handling di level dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — penskalaan PV ↔ engineering units; fault handling di level — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penskalaan PV ↔ engineering units dan fault handling di level bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penskalaan PV ↔ engineering units dan fault handling di level dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level diambil kasus yang memuat penskalaan PV ↔ engineering units, lalu penskalaan PV ↔ engineering units dan fault handling di level dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penskalaan PV ↔ engineering units dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penskalaan PV ↔ engineering units dan fault handling di level harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penskalaan PV ↔ engineering units tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait penskalaan PV ↔ engineering units dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — penskalaan PV ↔ engineering units; fault handling di level — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level. Pada akhir subbab, pembaca sanggup membedakan penskalaan PV ↔ engineering units dari fault handling di level dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dalam batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — penskalaan PV ↔ engineering units; fault handling di level — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang penskalaan PV ↔ engineering units dan fault handling di level untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata; Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diambil kasus yang memuat isyarat analog pada PLC — 4–20 mA (live-zero), lalu isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data isyarat analog pada PLC — 4–20 mA (live-zero) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diambil kasus yang memuat isyarat analog pada PLC — 4–20 mA (live-zero), lalu isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data isyarat analog pada PLC — 4–20 mA (live-zero) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diambil kasus yang memuat isyarat analog pada PLC — 4–20 mA (live-zero), lalu isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data isyarat analog pada PLC — 4–20 mA (live-zero) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok isyarat analog pada PLC — 4–20 mA (live-zero) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus isyarat analog pada PLC — 4–20 mA (live-zero) dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data isyarat analog pada PLC — 4–20 mA (live-zero) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dalam pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diambil kasus yang memuat isyarat analog pada PLC — 4–20 mA (live-zero), lalu isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data isyarat analog pada PLC — 4–20 mA (live-zero) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level; Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah; Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level; Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penskalaan PV ↔ engineering units dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok hubungan dasar penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penskalaan PV ↔ engineering units dan fault handling di level dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — penskalaan PV ↔ engineering units; fault handling di level — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penskalaan PV ↔ engineering units dan fault handling di level bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penskalaan PV ↔ engineering units dan fault handling di level dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level diambil kasus yang memuat penskalaan PV ↔ engineering units, lalu penskalaan PV ↔ engineering units dan fault handling di level dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penskalaan PV ↔ engineering units dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penskalaan PV ↔ engineering units dan fault handling di level harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab berikutnya ("Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penskalaan PV ↔ engineering units dan fault handling di level meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Ke depan, hasilnya diteruskan ke "Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada penskalaan PV ↔ engineering units dan fault handling di level, kekeliruan khas pembaca adalah tertukar antara penskalaan PV ↔ engineering units dan fault handling di level, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Pada akhir subbab, pembaca sanggup membedakan penskalaan PV ↔ engineering units dari fault handling di level dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme penskalaan PV ↔ engineering units dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penskalaan PV ↔ engineering units dan fault handling di level, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (penskalaan PV ↔ engineering units; fault handling di level) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penskalaan PV ↔ engineering units dan fault handling di level.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level yang memuat penskalaan PV ↔ engineering units: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada penskalaan PV ↔ engineering units dan fault handling di level baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penskalaan PV ↔ engineering units diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada penskalaan PV ↔ engineering units dan fault handling di level ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Pada akhir subbab, pembaca sanggup membedakan penskalaan PV ↔ engineering units dari fault handling di level dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penskalaan PV ↔ engineering units dan fault handling di level, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — penskalaan PV ↔ engineering units; fault handling di level — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penskalaan PV ↔ engineering units dan fault handling di level.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level yang memuat penskalaan PV ↔ engineering units: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada penskalaan PV ↔ engineering units dan fault handling di level baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penskalaan PV ↔ engineering units diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme penskalaan PV ↔ engineering units dan fault handling di level langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penskalaan PV ↔ engineering units — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penskalaan PV ↔ engineering units dan fault handling di level dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — penskalaan PV ↔ engineering units; fault handling di level — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penskalaan PV ↔ engineering units dan fault handling di level bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penskalaan PV ↔ engineering units dan fault handling di level dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level diambil kasus yang memuat penskalaan PV ↔ engineering units, lalu penskalaan PV ↔ engineering units dan fault handling di level dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penskalaan PV ↔ engineering units dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penskalaan PV ↔ engineering units dan fault handling di level harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penskalaan PV ↔ engineering units tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai penskalaan PV ↔ engineering units dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penskalaan PV ↔ engineering units dan fault handling di level, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — penskalaan PV ↔ engineering units; fault handling di level — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penskalaan PV ↔ engineering units dan fault handling di level.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level yang memuat penskalaan PV ↔ engineering units: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada penskalaan PV ↔ engineering units dan fault handling di level baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penskalaan PV ↔ engineering units diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penskalaan PV ↔ engineering units dan fault handling di level, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami penskalaan PV ↔ engineering units dan fault handling di level untuk dipakai pada bab berikutnya, "Model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —; Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata; Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Pada akhir subbab, pembaca sanggup membedakan isyarat analog pada PLC — 4–20 mA (live-zero) dari 0–10 V — dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — meletakkan bekal bagi seluruh rangkaian model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) pada subbab ini</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus isyarat analog pada PLC — 4–20 mA (live-zero) dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data isyarat analog pada PLC — 4–20 mA (live-zero) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok isyarat analog pada PLC — 4–20 mA (live-zero) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V —) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — diambil kasus yang memuat isyarat analog pada PLC — 4–20 mA (live-zero), lalu isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data isyarat analog pada PLC — 4–20 mA (live-zero) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, kekeliruan khas pembaca adalah tertukar antara isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — secara tepat dalam rangkaian model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai isyarat analog pada PLC — 4–20 mA (live-zero) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam isyarat analog pada PLC — 4–20 mA (live-zero) dalam model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —</li>
    <li>Pokok 0–10 V — pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — isyarat analog pada PLC — 4–20 mA (live-zero); 0–10 V — — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — yang memuat isyarat analog pada PLC — 4–20 mA (live-zero): diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada isyarat analog pada PLC — 4–20 mA (live-zero) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V —" sebagai bekal masuk; tanpa bekal itu, isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk isyarat analog pada PLC — 4–20 mA (live-zero) dan 0–10 V — untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah; Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada; Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, teori kendali, penalaan PID mendalam, dan struktur kaskade ada meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung teori kendali pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme teori kendali, penalaan PID mendalam, dan struktur kaskade ada langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teori kendali, penalaan PID mendalam, dan struktur kaskade ada diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teori kendali, penalaan PID mendalam, dan struktur kaskade ada pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teori kendali dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teori kendali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teori kendali, penalaan PID mendalam, dan struktur kaskade ada sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok teori kendali tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (teori kendali; penalaan PID mendalam; dan struktur kaskade ada) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pada akhir subbab, pembaca sanggup membedakan teori kendali dari penalaan PID mendalam dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teori kendali, penalaan PID mendalam, dan struktur kaskade ada, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teori kendali, penalaan PID mendalam, dan struktur kaskade ada.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada yang memuat teori kendali: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teori kendali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada") dan subbab berikutnya ("Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai teori kendali, penalaan PID mendalam, dan struktur kaskade ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teori kendali, penalaan PID mendalam, dan struktur kaskade ada secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teori kendali dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai teori kendali dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada</li>
    <li>Pokok penalaan PID mendalam pada subbab ini</li>
    <li>Pokok dan struktur kaskade ada pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teori kendali, penalaan PID mendalam, dan struktur kaskade ada dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — teori kendali; penalaan PID mendalam; dan struktur kaskade ada — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teori kendali, penalaan PID mendalam, dan struktur kaskade ada bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada diambil kasus yang memuat teori kendali, lalu teori kendali, penalaan PID mendalam, dan struktur kaskade ada dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teori kendali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teori kendali, penalaan PID mendalam, dan struktur kaskade ada harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam teori kendali, penalaan PID mendalam, dan struktur kaskade ada" sebagai bekal masuk; tanpa bekal itu, teori kendali, penalaan PID mendalam, dan struktur kaskade ada kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada untuk dipakai pada bab berikutnya, "Keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang teori kendali, penalaan PID mendalam, dan struktur kaskade ada dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian penskalaan PV ↔ engineering units dan fault handling di level dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level; Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level; Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian penskalaan PV ↔ engineering units dan fault handling di level dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penskalaan PV ↔ engineering units — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian penskalaan PV ↔ engineering units dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (penskalaan PV ↔ engineering units; fault handling di level) diurai lebih dulu, sebab kekeliruan pada keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penskalaan PV ↔ engineering units dan fault handling di level meletakkan bekal bagi seluruh rangkaian keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penskalaan PV ↔ engineering units dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (penskalaan PV ↔ engineering units; fault handling di level) diurai lebih dulu, sebab kekeliruan pada keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian penskalaan PV ↔ engineering units dan fault handling di level dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian penskalaan PV ↔ engineering units dan fault handling di level dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penskalaan PV ↔ engineering units dan fault handling di level rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penskalaan PV ↔ engineering units dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung penskalaan PV ↔ engineering units pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penskalaan PV ↔ engineering units dan fault handling di level dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — penskalaan PV ↔ engineering units; fault handling di level — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penskalaan PV ↔ engineering units dan fault handling di level bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penskalaan PV ↔ engineering units dan fault handling di level dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini diambil kasus yang memuat penskalaan PV ↔ engineering units, lalu penskalaan PV ↔ engineering units dan fault handling di level dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penskalaan PV ↔ engineering units dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penskalaan PV ↔ engineering units dan fault handling di level harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penskalaan PV ↔ engineering units tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan penskalaan PV ↔ engineering units dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok fault handling di level pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (penskalaan PV ↔ engineering units; fault handling di level) diurai lebih dulu, sebab kekeliruan pada keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level") dan subbab berikutnya ("Salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penskalaan PV ↔ engineering units dan fault handling di level rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penskalaan PV ↔ engineering units dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penskalaan PV ↔ engineering units dan fault handling di level sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — penskalaan PV ↔ engineering units; fault handling di level — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penskalaan PV ↔ engineering units dan fault handling di level diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penskalaan PV ↔ engineering units dan fault handling di level pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penskalaan PV ↔ engineering units dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada penskalaan PV ↔ engineering units dan fault handling di level, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penskalaan PV ↔ engineering units yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penskalaan PV ↔ engineering units dan fault handling di level dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan penskalaan PV ↔ engineering units dan fault handling di level pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penskalaan PV ↔ engineering units dan fault handling di level sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penskalaan PV ↔ engineering units dan fault handling di level rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dan fault handling di level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penskalaan PV ↔ engineering units dan fault handling di level secara tepat dalam rangkaian keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penskalaan PV ↔ engineering units dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam penskalaan PV ↔ engineering units dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini</li>
    <li>Pokok fault handling di level pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penskalaan PV ↔ engineering units dan fault handling di level dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — penskalaan PV ↔ engineering units; fault handling di level — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penskalaan PV ↔ engineering units dan fault handling di level bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penskalaan PV ↔ engineering units dan fault handling di level dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini diambil kasus yang memuat penskalaan PV ↔ engineering units, lalu penskalaan PV ↔ engineering units dan fault handling di level dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penskalaan PV ↔ engineering units dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penskalaan PV ↔ engineering units dan fault handling di level harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dan fault handling di level") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai penskalaan PV ↔ engineering units dan fault handling di level" sebagai bekal masuk; tanpa bekal itu, penskalaan PV ↔ engineering units dan fault handling di level kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan penskalaan PV ↔ engineering units dan fault handling di level dengan bahasan lain di buku ini dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (siklus scan PLC: baca input, eksekusi logika, tulis output); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok PLC, SCADA, dan Otomasi Pabrik. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sinyal Kontinu: Analog 4–20 mA, Penskalaan, dan PID di Dalam PLC dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
