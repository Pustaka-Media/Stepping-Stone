<h1>KPI Perawatan: MTBF, MTTR, dan OEE</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Metrik dan indikator perawatan: MTBF/MTTR/MTTF; availability; wrench time; schedule compliance; backlog; pekerjaan terencana versus darurat; OEE (availability–performance–quality) dan TEEP; benchmark dan target realistis; cara membaca tren; dashboard eksekutif. Definisi dasar metrik ada di Buku 01 (Rekayasa Terapan dan Keandalan) dan perlakuan rekayasanya di Buku 07 (Rekayasa Terapan dan Keandalan); definisi operasional schedule compliance dan backlog mengikuti Buku 26 (Rekayasa Terapan dan Keandalan); di sini KPI, target, dan pelaporan. TIDAK membahas availability/maintainability sebagai subjek rekayasa (milik Buku 07 (Rekayasa Terapan dan Keandalan)), tidak membahas manajemen shift dan produksi (di luar cakupan seri ini), dan tidak membahas integrasi CMMS (milik Buku 24 (Rekayasa Terapan dan Keandalan))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem RCM mulai dari fungsi, bukan dari komponen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RCM mulai dari fungsi, bukan dari komponen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem RCM mulai dari fungsi, bukan dari komponen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE untuk dipakai pada bab berikutnya, "Model teoretis untuk schedule compliance". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: KPI Perawatan: MTBF, MTTR, dan OEE dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Model teoretis untuk schedule compliance</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian schedule compliance dan kedudukannya dalam bab ini; Mekanisme schedule compliance langkah demi langkah; Batas keabsahan dan kegagalan model schedule compliance; Salah tafsir yang lazim mengenai schedule compliance. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk schedule compliance sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian schedule compliance dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian model teoretis untuk schedule compliance. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok schedule compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian schedule compliance dalam model teoretis untuk schedule compliance</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schedule compliance dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — RCM mulai dari fungsi, bukan dari komponen. Pembaca dikenalkan pada kosakata pokoknya — schedule compliance — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk schedule compliance, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schedule compliance bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schedule compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk schedule compliance diambil kasus yang memuat schedule compliance, lalu schedule compliance dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schedule compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk schedule compliance. Ruang subbab berikutnya ("Mekanisme schedule compliance langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, schedule compliance meletakkan bekal bagi seluruh rangkaian model teoretis untuk schedule compliance. Ke depan, hasilnya diteruskan ke "Mekanisme schedule compliance langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk schedule compliance dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme schedule compliance langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian model teoretis untuk schedule compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme schedule compliance langkah demi langkah dalam model teoretis untuk schedule compliance</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schedule compliance dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (schedule compliance) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk schedule compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schedule compliance bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schedule compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk schedule compliance diambil kasus yang memuat schedule compliance, lalu schedule compliance dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schedule compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk schedule compliance dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian schedule compliance dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian schedule compliance dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk schedule compliance dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada schedule compliance, kekeliruan khas pembaca adalah tertukar antara schedule compliance dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian model teoretis untuk schedule compliance. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok schedule compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk schedule compliance</li>
    <li>Pokok kegagalan model schedule compliance pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schedule compliance, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (schedule compliance) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk schedule compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schedule compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schedule compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk schedule compliance yang memuat schedule compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada schedule compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schedule compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schedule compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk schedule compliance. Ruang subbab sebelumnya ("Mekanisme schedule compliance langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme schedule compliance langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian model teoretis untuk schedule compliance. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schedule compliance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai schedule compliance dalam model teoretis untuk schedule compliance</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schedule compliance sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: run-to-failure sah untuk mode tanpa konsekuensi serius. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schedule compliance diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schedule compliance pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada schedule compliance, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schedule compliance dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk schedule compliance. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model schedule compliance") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schedule compliance sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada schedule compliance rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk schedule compliance. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perawatan intrusif berlebih justru dapat memicu cacat baru, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian model teoretis untuk schedule compliance. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schedule compliance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan schedule compliance dalam model teoretis untuk schedule compliance</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schedule compliance sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (schedule compliance) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk schedule compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schedule compliance diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schedule compliance pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada schedule compliance, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schedule compliance dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk schedule compliance. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai schedule compliance") dan subbab berikutnya ("Sintesis sementara mengenai schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schedule compliance sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada schedule compliance rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk schedule compliance. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tujuh pertanyaan Moubray menuntun analisis RCM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian model teoretis untuk schedule compliance. Pada akhir subbab, pembaca sanggup membedakan schedule compliance dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk schedule compliance.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai schedule compliance dalam model teoretis untuk schedule compliance</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schedule compliance, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schedule compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schedule compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk schedule compliance yang memuat schedule compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada schedule compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schedule compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schedule compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk schedule compliance dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk schedule compliance untuk dipakai pada bab berikutnya, "Studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem RCM mulai dari fungsi, bukan dari komponen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian di sini KPI, target, dan pelaporan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar di sini KPI, target, dan pelaporan; Bukti, data, dan contoh pendukung di sini KPI, target, dan pelaporan; Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian di sini KPI, target, dan pelaporan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini KPI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian di sini KPI dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini KPI, target, dan pelaporan sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — di sini KPI; target; dan pelaporan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini KPI, target, dan pelaporan diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini KPI, target, dan pelaporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini KPI dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada di sini KPI, target, dan pelaporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini KPI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini KPI, target, dan pelaporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini KPI, target, dan pelaporan meletakkan bekal bagi seluruh rangkaian studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini KPI, target, dan pelaporan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini KPI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata</li>
    <li>Pokok hubungan dasar di sini KPI pada subbab ini</li>
    <li>Pokok target pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini KPI, target, dan pelaporan dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — di sini KPI; target; dan pelaporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini KPI, target, dan pelaporan bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini KPI, target, dan pelaporan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata diambil kasus yang memuat di sini KPI, lalu di sini KPI, target, dan pelaporan dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini KPI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini KPI, target, dan pelaporan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Ruang subbab sebelumnya ("Pengertian di sini KPI, target, dan pelaporan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian di sini KPI, target, dan pelaporan dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini KPI, target, dan pelaporan, kekeliruan khas pembaca adalah tertukar antara di sini KPI dan target, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan di sini KPI dari target dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung di sini KPI pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini KPI, target, dan pelaporan, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (di sini KPI; target; dan pelaporan) diurai lebih dulu, sebab kekeliruan pada studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini KPI, target, dan pelaporan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini KPI, target, dan pelaporan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata yang memuat di sini KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada di sini KPI, target, dan pelaporan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini KPI, target, dan pelaporan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar di sini KPI, target, dan pelaporan") dan subbab berikutnya ("Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan di sini KPI dari target dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini KPI dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini KPI, target, dan pelaporan sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Pembaca dikenalkan pada kosakata pokoknya — di sini KPI; target; dan pelaporan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini KPI, target, dan pelaporan diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini KPI, target, dan pelaporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini KPI dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada di sini KPI, target, dan pelaporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini KPI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini KPI, target, dan pelaporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung di sini KPI, target, dan pelaporan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini KPI, target, dan pelaporan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada di sini KPI, target, dan pelaporan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RCM mulai dari fungsi, bukan dari komponen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini KPI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan di sini KPI dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini KPI, target, dan pelaporan sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (di sini KPI; target; dan pelaporan) diurai lebih dulu, sebab kekeliruan pada studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini KPI, target, dan pelaporan diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini KPI, target, dan pelaporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini KPI dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada di sini KPI, target, dan pelaporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini KPI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini KPI, target, dan pelaporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan") dan subbab berikutnya ("Sintesis sementara mengenai di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini KPI, target, dan pelaporan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada di sini KPI, target, dan pelaporan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini KPI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini KPI dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini KPI, target, dan pelaporan dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (di sini KPI; target; dan pelaporan) diurai lebih dulu, sebab kekeliruan pada studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini KPI, target, dan pelaporan bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini KPI, target, dan pelaporan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata diambil kasus yang memuat di sini KPI, lalu di sini KPI, target, dan pelaporan dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini KPI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini KPI, target, dan pelaporan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata untuk dipakai pada bab berikutnya, "Keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan studi kasus: di sini KPI, target, dan pelaporan pada sistem nyata dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian definisi operasional schedule compliance dan backlog mengikuti dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti; Mekanisme definisi operasional schedule compliance dan backlog mengikuti langkah demi langkah; Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian definisi operasional schedule compliance dan backlog mengikuti dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan definisi operasional schedule compliance dari backlog mengikuti dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian definisi operasional schedule compliance dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: definisi operasional schedule compliance dan backlog mengikuti dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — definisi operasional schedule compliance; backlog mengikuti — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada definisi operasional schedule compliance dan backlog mengikuti bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal definisi operasional schedule compliance dan backlog mengikuti dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini diambil kasus yang memuat definisi operasional schedule compliance, lalu definisi operasional schedule compliance dan backlog mengikuti dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data definisi operasional schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga definisi operasional schedule compliance dan backlog mengikuti harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, definisi operasional schedule compliance dan backlog mengikuti meletakkan bekal bagi seluruh rangkaian keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini dengan pakem tujuh pertanyaan Moubray menuntun analisis RCM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada definisi operasional schedule compliance dan backlog mengikuti, kekeliruan khas pembaca adalah tertukar antara definisi operasional schedule compliance dan backlog mengikuti, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai definisi operasional schedule compliance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar definisi operasional schedule compliance pada subbab ini</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: definisi operasional schedule compliance dan backlog mengikuti dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — definisi operasional schedule compliance; backlog mengikuti — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada definisi operasional schedule compliance dan backlog mengikuti bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal definisi operasional schedule compliance dan backlog mengikuti dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini diambil kasus yang memuat definisi operasional schedule compliance, lalu definisi operasional schedule compliance dan backlog mengikuti dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data definisi operasional schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga definisi operasional schedule compliance dan backlog mengikuti harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian definisi operasional schedule compliance dan backlog mengikuti dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme definisi operasional schedule compliance dan backlog mengikuti langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian definisi operasional schedule compliance dan backlog mengikuti dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme definisi operasional schedule compliance dan backlog mengikuti langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada definisi operasional schedule compliance dan backlog mengikuti, kekeliruan khas pembaca adalah tertukar antara definisi operasional schedule compliance dan backlog mengikuti, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme definisi operasional schedule compliance dan backlog mengikuti langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan definisi operasional schedule compliance dari backlog mengikuti dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme definisi operasional schedule compliance dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini</li>
    <li>Pokok backlog mengikuti langkah demi langkah pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: definisi operasional schedule compliance dan backlog mengikuti dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — definisi operasional schedule compliance; backlog mengikuti — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada definisi operasional schedule compliance dan backlog mengikuti bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal definisi operasional schedule compliance dan backlog mengikuti dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini diambil kasus yang memuat definisi operasional schedule compliance, lalu definisi operasional schedule compliance dan backlog mengikuti dikerjakan mengikuti pakem perawatan intrusif berlebih justru dapat memicu cacat baru sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data definisi operasional schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga definisi operasional schedule compliance dan backlog mengikuti harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti") dan subbab berikutnya ("Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada definisi operasional schedule compliance dan backlog mengikuti, kekeliruan khas pembaca adalah tertukar antara definisi operasional schedule compliance dan backlog mengikuti, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan definisi operasional schedule compliance dari backlog mengikuti dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai definisi operasional schedule compliance dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: definisi operasional schedule compliance dan backlog mengikuti dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — definisi operasional schedule compliance; backlog mengikuti — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada definisi operasional schedule compliance dan backlog mengikuti bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal definisi operasional schedule compliance dan backlog mengikuti dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini diambil kasus yang memuat definisi operasional schedule compliance, lalu definisi operasional schedule compliance dan backlog mengikuti dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data definisi operasional schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga definisi operasional schedule compliance dan backlog mengikuti harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme definisi operasional schedule compliance dan backlog mengikuti langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme definisi operasional schedule compliance dan backlog mengikuti langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang definisi operasional schedule compliance dan backlog mengikuti", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada definisi operasional schedule compliance dan backlog mengikuti, kekeliruan khas pembaca adalah tertukar antara definisi operasional schedule compliance dan backlog mengikuti, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok definisi operasional schedule compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang definisi operasional schedule compliance dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah definisi operasional schedule compliance dan backlog mengikuti, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (definisi operasional schedule compliance; backlog mengikuti) diurai lebih dulu, sebab kekeliruan pada keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks definisi operasional schedule compliance dan backlog mengikuti.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada definisi operasional schedule compliance dan backlog mengikuti, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini yang memuat definisi operasional schedule compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada definisi operasional schedule compliance dan backlog mengikuti baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada definisi operasional schedule compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada definisi operasional schedule compliance dan backlog mengikuti, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan definisi operasional schedule compliance dan backlog mengikuti dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang schedule compliance". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada definisi operasional schedule compliance dan backlog mengikuti ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Batas keabsahan uraian tentang schedule compliance</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme schedule compliance langkah demi langkah; Penerapan schedule compliance pada kasus nyata; Salah tafsir yang lazim mengenai schedule compliance; Sejarah singkat pemahaman tentang schedule compliance. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang schedule compliance sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme schedule compliance langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian batas keabsahan uraian tentang schedule compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme schedule compliance langkah demi langkah dalam batas keabsahan uraian tentang schedule compliance</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schedule compliance sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schedule compliance diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schedule compliance pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada schedule compliance, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schedule compliance dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang schedule compliance. Ruang subbab berikutnya ("Penerapan schedule compliance pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, schedule compliance meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang schedule compliance. Ke depan, hasilnya diteruskan ke "Penerapan schedule compliance pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schedule compliance sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada schedule compliance rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang schedule compliance. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perawatan intrusif berlebih justru dapat memicu cacat baru, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan schedule compliance pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian batas keabsahan uraian tentang schedule compliance. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schedule compliance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan schedule compliance pada kasus nyata dalam batas keabsahan uraian tentang schedule compliance</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schedule compliance sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schedule compliance diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schedule compliance pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada schedule compliance, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schedule compliance dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang schedule compliance. Ruang subbab sebelumnya ("Mekanisme schedule compliance langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme schedule compliance langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schedule compliance sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada schedule compliance rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang schedule compliance. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian batas keabsahan uraian tentang schedule compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai schedule compliance dalam batas keabsahan uraian tentang schedule compliance</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schedule compliance dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (schedule compliance) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang schedule compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schedule compliance bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schedule compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang schedule compliance diambil kasus yang memuat schedule compliance, lalu schedule compliance dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schedule compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang schedule compliance. Ruang subbab sebelumnya ("Penerapan schedule compliance pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan schedule compliance pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang schedule compliance dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada schedule compliance, kekeliruan khas pembaca adalah tertukar antara schedule compliance dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian batas keabsahan uraian tentang schedule compliance. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok schedule compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang schedule compliance dalam batas keabsahan uraian tentang schedule compliance</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schedule compliance, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schedule compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schedule compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang schedule compliance yang memuat schedule compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada schedule compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schedule compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schedule compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang schedule compliance dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai schedule compliance") dan subbab berikutnya ("Sintesis sementara mengenai schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian batas keabsahan uraian tentang schedule compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai schedule compliance dalam batas keabsahan uraian tentang schedule compliance</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schedule compliance sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schedule compliance diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schedule compliance pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada schedule compliance, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schedule compliance dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang schedule compliance. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang schedule compliance untuk dipakai pada bab berikutnya, "Model teoretis untuk wrench time". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem RCM mulai dari fungsi, bukan dari komponen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schedule compliance sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model teoretis untuk wrench time</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian wrench time dan kedudukannya dalam bab ini; Penerapan wrench time pada kasus nyata; Batas keabsahan dan kegagalan model wrench time; Salah tafsir yang lazim mengenai wrench time. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk wrench time sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wrench time dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian model teoretis untuk wrench time. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wrench time tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wrench time dalam model teoretis untuk wrench time</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wrench time dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wrench time bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wrench time dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk wrench time diambil kasus yang memuat wrench time, lalu wrench time dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wrench time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wrench time harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk wrench time. Ruang subbab berikutnya ("Penerapan wrench time pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wrench time meletakkan bekal bagi seluruh rangkaian model teoretis untuk wrench time. Ke depan, hasilnya diteruskan ke "Penerapan wrench time pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk wrench time dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan wrench time pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian model teoretis untuk wrench time. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wrench time tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan wrench time pada kasus nyata dalam model teoretis untuk wrench time</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: run-to-failure sah untuk mode tanpa konsekuensi serius. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk wrench time. Ruang subbab sebelumnya ("Pengertian wrench time dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wrench time dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada wrench time ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian model teoretis untuk wrench time. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wrench time — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk wrench time</li>
    <li>Pokok kegagalan model wrench time pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wrench time dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wrench time bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wrench time dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk wrench time diambil kasus yang memuat wrench time, lalu wrench time dikerjakan mengikuti pakem perawatan intrusif berlebih justru dapat memicu cacat baru sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wrench time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wrench time harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk wrench time. Ruang subbab sebelumnya ("Penerapan wrench time pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan wrench time pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk wrench time dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian model teoretis untuk wrench time. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wrench time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wrench time dalam model teoretis untuk wrench time</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — wrench time — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk wrench time, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk wrench time. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model wrench time") dan subbab berikutnya ("Pertanyaan terbuka terkait wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada wrench time ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian model teoretis untuk wrench time. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wrench time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait wrench time dalam model teoretis untuk wrench time</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wrench time dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — RCM mulai dari fungsi, bukan dari komponen. Istilah penyusunnya — wrench time — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk wrench time. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wrench time bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wrench time dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk wrench time diambil kasus yang memuat wrench time, lalu wrench time dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wrench time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wrench time harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk wrench time. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk wrench time untuk dipakai pada bab berikutnya, "Pendalaman: cara membaca tren". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk wrench time dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pendalaman: cara membaca tren</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian cara membaca tren dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model cara membaca tren; Salah tafsir yang lazim mengenai cara membaca tren; Sejarah singkat pemahaman tentang cara membaca tren. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: cara membaca tren sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian cara membaca tren dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian pendalaman: cara membaca tren. Pada akhir subbab, pembaca sanggup membedakan cara membaca tren dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: cara membaca tren.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian cara membaca tren dalam pendalaman: cara membaca tren</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara membaca tren dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — cara membaca tren — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: cara membaca tren. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara membaca tren bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara membaca tren dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: cara membaca tren diambil kasus yang memuat cara membaca tren, lalu cara membaca tren dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara membaca tren dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara membaca tren harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: cara membaca tren. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cara membaca tren meletakkan bekal bagi seluruh rangkaian pendalaman: cara membaca tren. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pendalaman: cara membaca tren dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian pendalaman: cara membaca tren. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara membaca tren — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: cara membaca tren</li>
    <li>Pokok kegagalan model cara membaca tren pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cara membaca tren sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Pembaca dikenalkan pada kosakata pokoknya — cara membaca tren — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: cara membaca tren, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cara membaca tren diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cara membaca tren pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cara membaca tren dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada cara membaca tren, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cara membaca tren yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cara membaca tren dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: cara membaca tren. Ruang subbab sebelumnya ("Pengertian cara membaca tren dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian cara membaca tren dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cara membaca tren sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian pendalaman: cara membaca tren. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara membaca tren — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai cara membaca tren dalam pendalaman: cara membaca tren</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cara membaca tren sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (cara membaca tren) diurai lebih dulu, sebab kekeliruan pada pendalaman: cara membaca tren umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cara membaca tren diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cara membaca tren pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cara membaca tren dari awal sampai akhir: rumusan soal, penerapan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding pada cara membaca tren, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cara membaca tren yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cara membaca tren dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: cara membaca tren. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model cara membaca tren") dan subbab berikutnya ("Sejarah singkat pemahaman tentang cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model cara membaca tren" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cara membaca tren sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cara membaca tren rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: cara membaca tren. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian pendalaman: cara membaca tren. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara membaca tren — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang cara membaca tren dalam pendalaman: cara membaca tren</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara membaca tren dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — run-to-failure sah untuk mode tanpa konsekuensi serius. Pembaca dikenalkan pada kosakata pokoknya — cara membaca tren — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: cara membaca tren, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara membaca tren bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara membaca tren dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: cara membaca tren diambil kasus yang memuat cara membaca tren, lalu cara membaca tren dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara membaca tren dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara membaca tren harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: cara membaca tren. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai cara membaca tren") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai cara membaca tren" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pendalaman: cara membaca tren dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian pendalaman: cara membaca tren. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cara membaca tren dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam cara membaca tren dalam pendalaman: cara membaca tren</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara membaca tren dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — cara membaca tren — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: cara membaca tren, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara membaca tren bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara membaca tren dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: cara membaca tren diambil kasus yang memuat cara membaca tren, lalu cara membaca tren dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara membaca tren dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara membaca tren harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: cara membaca tren. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang cara membaca tren") dan subbab berikutnya ("Sintesis sementara mengenai cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang cara membaca tren" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pendalaman: cara membaca tren dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian pendalaman: cara membaca tren. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cara membaca tren tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai cara membaca tren dalam pendalaman: cara membaca tren</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara membaca tren dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — cara membaca tren — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: cara membaca tren. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara membaca tren bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara membaca tren dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: cara membaca tren diambil kasus yang memuat cara membaca tren, lalu cara membaca tren dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara membaca tren dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara membaca tren harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: cara membaca tren dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam cara membaca tren" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: cara membaca tren untuk dipakai pada bab berikutnya, "Bukti dan data mengenai di sini KPI, target, dan pelaporan". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pendalaman: cara membaca tren dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bukti dan data mengenai di sini KPI, target, dan pelaporan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui penerapan di sini KPI, target, dan pelaporan pada kasus nyata; Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan; Pertanyaan terbuka terkait di sini KPI, target, dan pelaporan; Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai di sini KPI, target, dan pelaporan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan di sini KPI, target, dan pelaporan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian bukti dan data mengenai di sini KPI, target, dan pelaporan. Pada akhir subbab, pembaca sanggup membedakan di sini KPI dari target dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai di sini KPI, target, dan pelaporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan di sini KPI dalam bukti dan data mengenai di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini KPI, target, dan pelaporan, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — di sini KPI; target; dan pelaporan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai di sini KPI, target, dan pelaporan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini KPI, target, dan pelaporan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini KPI, target, dan pelaporan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai di sini KPI, target, dan pelaporan yang memuat di sini KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada di sini KPI, target, dan pelaporan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini KPI, target, dan pelaporan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai di sini KPI, target, dan pelaporan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini KPI, target, dan pelaporan meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai di sini KPI, target, dan pelaporan. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada di sini KPI, target, dan pelaporan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (OEE mengukur ketersediaan, kinerja, dan mutu sekaligus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian bukti dan data mengenai di sini KPI, target, dan pelaporan. Pada akhir subbab, pembaca sanggup membedakan di sini KPI dari target dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai di sini KPI, target, dan pelaporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini KPI dalam bukti dan data mengenai di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini KPI, target, dan pelaporan, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Unsur istilah yang menyusunnya (di sini KPI; target; dan pelaporan) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai di sini KPI, target, dan pelaporan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini KPI, target, dan pelaporan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini KPI, target, dan pelaporan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai di sini KPI, target, dan pelaporan yang memuat di sini KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada di sini KPI, target, dan pelaporan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini KPI, target, dan pelaporan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai di sini KPI, target, dan pelaporan. Ruang subbab sebelumnya ("Penerapan di sini KPI, target, dan pelaporan pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan di sini KPI, target, dan pelaporan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tujuh pertanyaan Moubray menuntun analisis RCM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada di sini KPI, target, dan pelaporan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian bukti dan data mengenai di sini KPI, target, dan pelaporan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini KPI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini KPI dalam bukti dan data mengenai di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini KPI, target, dan pelaporan dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — di sini KPI; target; dan pelaporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai di sini KPI, target, dan pelaporan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini KPI, target, dan pelaporan bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini KPI, target, dan pelaporan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai di sini KPI, target, dan pelaporan diambil kasus yang memuat di sini KPI, lalu di sini KPI, target, dan pelaporan dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini KPI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini KPI, target, dan pelaporan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai di sini KPI, target, dan pelaporan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai di sini KPI, target, dan pelaporan dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian bukti dan data mengenai di sini KPI, target, dan pelaporan. Pada akhir subbab, pembaca sanggup membedakan di sini KPI dari target dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai di sini KPI, target, dan pelaporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang di sini KPI dalam bukti dan data mengenai di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini KPI, target, dan pelaporan sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (di sini KPI; target; dan pelaporan) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai di sini KPI, target, dan pelaporan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini KPI, target, dan pelaporan diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini KPI, target, dan pelaporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini KPI dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada di sini KPI, target, dan pelaporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini KPI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini KPI, target, dan pelaporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai di sini KPI, target, dan pelaporan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait di sini KPI, target, dan pelaporan") dan subbab berikutnya ("Sintesis sementara mengenai di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini KPI, target, dan pelaporan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian bukti dan data mengenai di sini KPI, target, dan pelaporan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini KPI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini KPI dalam bukti dan data mengenai di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini KPI, target, dan pelaporan sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — di sini KPI; target; dan pelaporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai di sini KPI, target, dan pelaporan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini KPI, target, dan pelaporan diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini KPI, target, dan pelaporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini KPI dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada di sini KPI, target, dan pelaporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini KPI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini KPI, target, dan pelaporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai di sini KPI, target, dan pelaporan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai di sini KPI, target, dan pelaporan untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami wrench time". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini KPI, target, dan pelaporan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Perbandingan pendekatan dalam memahami wrench time</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar wrench time; Salah tafsir yang lazim mengenai wrench time; Pertanyaan terbuka terkait wrench time; Teknik pengukuran yang terkait dengan wrench time. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami wrench time sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian perbandingan pendekatan dalam memahami wrench time. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wrench time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami wrench time</li>
    <li>Pokok hubungan dasar wrench time pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wrench time sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — wrench time — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami wrench time. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wrench time diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wrench time pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wrench time dari awal sampai akhir: rumusan soal, penerapan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding pada wrench time, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wrench time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wrench time dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami wrench time dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wrench time meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami wrench time. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wrench time sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada wrench time rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami wrench time. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian perbandingan pendekatan dalam memahami wrench time. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wrench time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wrench time dalam perbandingan pendekatan dalam memahami wrench time</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wrench time sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — wrench time — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami wrench time, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wrench time diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wrench time pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wrench time dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada wrench time, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wrench time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wrench time dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami wrench time dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar wrench time") dan subbab berikutnya ("Pertanyaan terbuka terkait wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wrench time sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada wrench time rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami wrench time. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian perbandingan pendekatan dalam memahami wrench time. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wrench time — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait wrench time dalam perbandingan pendekatan dalam memahami wrench time</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wrench time sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wrench time diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wrench time pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wrench time dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada wrench time, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wrench time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wrench time dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami wrench time dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wrench time") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wrench time sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian perbandingan pendekatan dalam memahami wrench time. Pada akhir subbab, pembaca sanggup membedakan wrench time dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami wrench time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan wrench time dalam perbandingan pendekatan dalam memahami wrench time</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wrench time sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wrench time diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wrench time pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wrench time dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada wrench time, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wrench time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wrench time dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami wrench time. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait wrench time") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wrench time sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada wrench time rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami wrench time. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perawatan intrusif berlebih justru dapat memicu cacat baru, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian perbandingan pendekatan dalam memahami wrench time. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wrench time — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wrench time dalam perbandingan pendekatan dalam memahami wrench time</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wrench time sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wrench time diringkas oleh pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wrench time pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wrench time dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada wrench time, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wrench time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wrench time dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami wrench time. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami wrench time untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar schedule compliance". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wrench time sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar schedule compliance</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar schedule compliance; Mekanisme schedule compliance langkah demi langkah; Batas keabsahan dan kegagalan model schedule compliance; Pertanyaan terbuka terkait schedule compliance. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar schedule compliance sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian pertanyaan terbuka seputar schedule compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar schedule compliance</li>
    <li>Pokok hubungan dasar schedule compliance pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schedule compliance, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (schedule compliance) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar schedule compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schedule compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schedule compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar schedule compliance yang memuat schedule compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada schedule compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schedule compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schedule compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar schedule compliance. Ruang subbab berikutnya ("Mekanisme schedule compliance langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, schedule compliance meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar schedule compliance. Ke depan, hasilnya diteruskan ke "Mekanisme schedule compliance langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada schedule compliance ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RCM mulai dari fungsi, bukan dari komponen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme schedule compliance langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian pertanyaan terbuka seputar schedule compliance. Pada akhir subbab, pembaca sanggup membedakan schedule compliance dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar schedule compliance.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme schedule compliance langkah demi langkah dalam pertanyaan terbuka seputar schedule compliance</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schedule compliance, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schedule compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schedule compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar schedule compliance yang memuat schedule compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada schedule compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schedule compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schedule compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar schedule compliance. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar schedule compliance") dan subbab berikutnya ("Batas keabsahan dan kegagalan model schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada schedule compliance ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (run-to-failure sah untuk mode tanpa konsekuensi serius); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian pertanyaan terbuka seputar schedule compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar schedule compliance</li>
    <li>Pokok kegagalan model schedule compliance pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schedule compliance dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schedule compliance bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schedule compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar schedule compliance diambil kasus yang memuat schedule compliance, lalu schedule compliance dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schedule compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar schedule compliance dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme schedule compliance langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme schedule compliance langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar schedule compliance dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian pertanyaan terbuka seputar schedule compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait schedule compliance dalam pertanyaan terbuka seputar schedule compliance</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schedule compliance sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — schedule compliance — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar schedule compliance, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schedule compliance diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schedule compliance pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada schedule compliance, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schedule compliance dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar schedule compliance. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model schedule compliance") dan subbab berikutnya ("Sejarah singkat pemahaman tentang schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schedule compliance sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian pertanyaan terbuka seputar schedule compliance. Pada akhir subbab, pembaca sanggup membedakan schedule compliance dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar schedule compliance.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang schedule compliance dalam pertanyaan terbuka seputar schedule compliance</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schedule compliance, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (schedule compliance) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar schedule compliance umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schedule compliance.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schedule compliance, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar schedule compliance yang memuat schedule compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada schedule compliance baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schedule compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schedule compliance, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar schedule compliance. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait schedule compliance") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam schedule compliance", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam schedule compliance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schedule compliance secara tepat dalam rangkaian pertanyaan terbuka seputar schedule compliance. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam schedule compliance dalam pertanyaan terbuka seputar schedule compliance</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schedule compliance dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — schedule compliance — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar schedule compliance. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schedule compliance bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schedule compliance dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar schedule compliance diambil kasus yang memuat schedule compliance, lalu schedule compliance dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schedule compliance harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar schedule compliance. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang schedule compliance") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang schedule compliance" sebagai bekal masuk; tanpa bekal itu, schedule compliance kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar schedule compliance untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar schedule compliance dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian OEE (availability–performance–quality) dan TEEP dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar OEE (availability–performance–quality) dan TEEP; Bukti, data, dan contoh pendukung OEE (availability–performance–quality) dan TEEP; Penerapan OEE (availability–performance–quality) dan TEEP pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian OEE (availability–performance–quality) dan TEEP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan OEE (availability–performance–quality) dan TEEP secara tepat dalam rangkaian salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Pada akhir subbab, pembaca sanggup membedakan OEE (availability–performance–quality) dari TEEP dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian OEE (availability–performance–quality) dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP</li>
    <li>Pokok TEEP pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: OEE (availability–performance–quality) dan TEEP dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Unsur istilah yang menyusunnya (OEE (availability–performance–quality); TEEP) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada OEE (availability–performance–quality) dan TEEP bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal OEE (availability–performance–quality) dan TEEP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP diambil kasus yang memuat OEE (availability–performance–quality), lalu OEE (availability–performance–quality) dan TEEP dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data OEE (availability–performance–quality) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga OEE (availability–performance–quality) dan TEEP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar OEE (availability–performance–quality) dan TEEP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, OEE (availability–performance–quality) dan TEEP meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar OEE (availability–performance–quality) dan TEEP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar OEE (availability–performance–quality) dan TEEP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan OEE (availability–performance–quality) dan TEEP secara tepat dalam rangkaian salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok OEE (availability–performance–quality) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP</li>
    <li>Pokok hubungan dasar OEE (availability–performance–quality) pada subbab ini</li>
    <li>Pokok TEEP pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti OEE (availability–performance–quality) dan TEEP sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Istilah penyusunnya — OEE (availability–performance–quality); TEEP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur OEE (availability–performance–quality) dan TEEP diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi OEE (availability–performance–quality) dan TEEP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus OEE (availability–performance–quality) dari awal sampai akhir: rumusan soal, penerapan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding pada OEE (availability–performance–quality) dan TEEP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data OEE (availability–performance–quality) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang OEE (availability–performance–quality) dan TEEP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian OEE (availability–performance–quality) dan TEEP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung OEE (availability–performance–quality) dan TEEP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian OEE (availability–performance–quality) dan TEEP dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, OEE (availability–performance–quality) dan TEEP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung OEE (availability–performance–quality) dan TEEP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil OEE (availability–performance–quality) dan TEEP sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada OEE (availability–performance–quality) dan TEEP rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung OEE (availability–performance–quality) dan TEEP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan OEE (availability–performance–quality) dan TEEP secara tepat dalam rangkaian salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Pada akhir subbab, pembaca sanggup membedakan OEE (availability–performance–quality) dari TEEP dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung OEE (availability–performance–quality) pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: OEE (availability–performance–quality) dan TEEP dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — OEE (availability–performance–quality); TEEP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada OEE (availability–performance–quality) dan TEEP bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal OEE (availability–performance–quality) dan TEEP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP diambil kasus yang memuat OEE (availability–performance–quality), lalu OEE (availability–performance–quality) dan TEEP dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data OEE (availability–performance–quality) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga OEE (availability–performance–quality) dan TEEP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar OEE (availability–performance–quality) dan TEEP") dan subbab berikutnya ("Penerapan OEE (availability–performance–quality) dan TEEP pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar OEE (availability–performance–quality) dan TEEP" sebagai bekal masuk; tanpa bekal itu, OEE (availability–performance–quality) dan TEEP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan OEE (availability–performance–quality) dan TEEP pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan OEE (availability–performance–quality) dan TEEP pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan OEE (availability–performance–quality) dan TEEP secara tepat dalam rangkaian salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Pada akhir subbab, pembaca sanggup membedakan OEE (availability–performance–quality) dari TEEP dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan OEE (availability–performance–quality) dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP</li>
    <li>Pokok TEEP pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti OEE (availability–performance–quality) dan TEEP sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — OEE (availability–performance–quality); TEEP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur OEE (availability–performance–quality) dan TEEP diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi OEE (availability–performance–quality) dan TEEP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus OEE (availability–performance–quality) dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada OEE (availability–performance–quality) dan TEEP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data OEE (availability–performance–quality) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang OEE (availability–performance–quality) dan TEEP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung OEE (availability–performance–quality) dan TEEP") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan OEE (availability–performance–quality) dan TEEP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung OEE (availability–performance–quality) dan TEEP" sebagai bekal masuk; tanpa bekal itu, OEE (availability–performance–quality) dan TEEP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan OEE (availability–performance–quality) dan TEEP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil OEE (availability–performance–quality) dan TEEP sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada OEE (availability–performance–quality) dan TEEP rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan OEE (availability–performance–quality) dan TEEP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan OEE (availability–performance–quality) dan TEEP secara tepat dalam rangkaian salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok OEE (availability–performance–quality) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan OEE (availability–performance–quality) dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP</li>
    <li>Pokok TEEP pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: OEE (availability–performance–quality) dan TEEP dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — RCM mulai dari fungsi, bukan dari komponen. Pembaca dikenalkan pada kosakata pokoknya — OEE (availability–performance–quality); TEEP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada OEE (availability–performance–quality) dan TEEP bertumpu pada pakem kelompok ini: run-to-failure sah untuk mode tanpa konsekuensi serius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal OEE (availability–performance–quality) dan TEEP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP diambil kasus yang memuat OEE (availability–performance–quality), lalu OEE (availability–performance–quality) dan TEEP dikerjakan mengikuti pakem perawatan intrusif berlebih justru dapat memicu cacat baru sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data OEE (availability–performance–quality) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga OEE (availability–performance–quality) dan TEEP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Ruang subbab sebelumnya ("Penerapan OEE (availability–performance–quality) dan TEEP pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam OEE (availability–performance–quality) dan TEEP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan OEE (availability–performance–quality) dan TEEP pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, OEE (availability–performance–quality) dan TEEP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam OEE (availability–performance–quality) dan TEEP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP dengan pakem tujuh pertanyaan Moubray menuntun analisis RCM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada OEE (availability–performance–quality) dan TEEP, kekeliruan khas pembaca adalah tertukar antara OEE (availability–performance–quality) dan TEEP, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam OEE (availability–performance–quality) dan TEEP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan OEE (availability–performance–quality) dan TEEP secara tepat dalam rangkaian salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok OEE (availability–performance–quality) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam OEE (availability–performance–quality) dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP</li>
    <li>Pokok TEEP pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: OEE (availability–performance–quality) dan TEEP dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — OEE (availability–performance–quality); TEEP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada OEE (availability–performance–quality) dan TEEP bertumpu pada pakem kelompok ini: run-to-failure sah untuk mode tanpa konsekuensi serius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal OEE (availability–performance–quality) dan TEEP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP diambil kasus yang memuat OEE (availability–performance–quality), lalu OEE (availability–performance–quality) dan TEEP dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data OEE (availability–performance–quality) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga OEE (availability–performance–quality) dan TEEP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan OEE (availability–performance–quality) dan TEEP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan OEE (availability–performance–quality) dan TEEP" sebagai bekal masuk; tanpa bekal itu, OEE (availability–performance–quality) dan TEEP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami cara membaca tren". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang OEE (availability–performance–quality) dan TEEP dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan pendekatan dalam memahami cara membaca tren</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian cara membaca tren dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar cara membaca tren; Mekanisme cara membaca tren langkah demi langkah; Pertanyaan terbuka terkait cara membaca tren. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami cara membaca tren sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian cara membaca tren dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian perbandingan pendekatan dalam memahami cara membaca tren. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cara membaca tren dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian cara membaca tren dalam perbandingan pendekatan dalam memahami cara membaca tren</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cara membaca tren, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — cara membaca tren — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami cara membaca tren, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cara membaca tren.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cara membaca tren, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami cara membaca tren yang memuat cara membaca tren: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada cara membaca tren baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cara membaca tren diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cara membaca tren, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami cara membaca tren. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cara membaca tren meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami cara membaca tren. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tujuh pertanyaan Moubray menuntun analisis RCM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian perbandingan pendekatan dalam memahami cara membaca tren. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara membaca tren — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami cara membaca tren</li>
    <li>Pokok hubungan dasar cara membaca tren pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cara membaca tren sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — cara membaca tren — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami cara membaca tren. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cara membaca tren diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cara membaca tren pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cara membaca tren dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada cara membaca tren, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cara membaca tren yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cara membaca tren dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami cara membaca tren dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian cara membaca tren dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme cara membaca tren langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian cara membaca tren dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme cara membaca tren langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cara membaca tren sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cara membaca tren rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami cara membaca tren. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme cara membaca tren langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian perbandingan pendekatan dalam memahami cara membaca tren. Pada akhir subbab, pembaca sanggup membedakan cara membaca tren dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami cara membaca tren.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme cara membaca tren langkah demi langkah dalam perbandingan pendekatan dalam memahami cara membaca tren</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cara membaca tren dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (cara membaca tren) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami cara membaca tren umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cara membaca tren bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cara membaca tren dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami cara membaca tren diambil kasus yang memuat cara membaca tren, lalu cara membaca tren dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cara membaca tren dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cara membaca tren harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami cara membaca tren. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar cara membaca tren") dan subbab berikutnya ("Pertanyaan terbuka terkait cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar cara membaca tren" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami cara membaca tren dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cara membaca tren, kekeliruan khas pembaca adalah tertukar antara cara membaca tren dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian perbandingan pendekatan dalam memahami cara membaca tren. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cara membaca tren dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait cara membaca tren dalam perbandingan pendekatan dalam memahami cara membaca tren</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cara membaca tren sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (cara membaca tren) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami cara membaca tren umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cara membaca tren diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cara membaca tren pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cara membaca tren dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada cara membaca tren, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cara membaca tren yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cara membaca tren dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami cara membaca tren. Ruang subbab sebelumnya ("Mekanisme cara membaca tren langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme cara membaca tren langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cara membaca tren sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian perbandingan pendekatan dalam memahami cara membaca tren. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara membaca tren — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang cara membaca tren dalam perbandingan pendekatan dalam memahami cara membaca tren</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cara membaca tren, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Istilah penyusunnya — cara membaca tren — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami cara membaca tren. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cara membaca tren.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cara membaca tren, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami cara membaca tren yang memuat cara membaca tren: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada cara membaca tren baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cara membaca tren diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cara membaca tren, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami cara membaca tren dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait cara membaca tren") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait cara membaca tren" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian perbandingan pendekatan dalam memahami cara membaca tren. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cara membaca tren — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan cara membaca tren dalam perbandingan pendekatan dalam memahami cara membaca tren</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cara membaca tren, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — cara membaca tren — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami cara membaca tren. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cara membaca tren.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cara membaca tren, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami cara membaca tren yang memuat cara membaca tren: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada cara membaca tren baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cara membaca tren diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cara membaca tren, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami cara membaca tren. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang cara membaca tren") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang cara membaca tren" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam cara membaca tren", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada cara membaca tren ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam cara membaca tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara membaca tren secara tepat dalam rangkaian perbandingan pendekatan dalam memahami cara membaca tren. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cara membaca tren tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam cara membaca tren dalam perbandingan pendekatan dalam memahami cara membaca tren</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cara membaca tren, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Unsur istilah yang menyusunnya (cara membaca tren) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami cara membaca tren umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cara membaca tren.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cara membaca tren, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami cara membaca tren yang memuat cara membaca tren: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada cara membaca tren baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cara membaca tren diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cara membaca tren, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami cara membaca tren. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan cara membaca tren") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan cara membaca tren" sebagai bekal masuk; tanpa bekal itu, cara membaca tren kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami cara membaca tren untuk dipakai pada bab berikutnya, "Teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar dashboard eksekutif. Definisi dasar metrik ada di Buku 01; Mekanisme dashboard eksekutif. Definisi dasar metrik ada di Buku 01 langkah demi langkah; Bukti, data, dan contoh pendukung dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 secara tepat dalam rangkaian teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Pada akhir subbab, pembaca sanggup membedakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — dashboard eksekutif. Definisi dasar metrik ada di Buku 01 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 diambil kasus yang memuat dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lalu dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dashboard eksekutif. Definisi dasar metrik ada di Buku 01 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar dashboard eksekutif. Definisi dasar metrik ada di Buku 01") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dashboard eksekutif. Definisi dasar metrik ada di Buku 01 meletakkan bekal bagi seluruh rangkaian teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar dashboard eksekutif. Definisi dasar metrik ada di Buku 01", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar dashboard eksekutif. Definisi dasar metrik ada di Buku 01</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 secara tepat dalam rangkaian teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dashboard eksekutif. Definisi dasar metrik ada di Buku 01 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</li>
    <li>Pokok hubungan dasar dashboard eksekutif. Definisi dasar metrik ada di Buku 01 pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dashboard eksekutif. Definisi dasar metrik ada di Buku 01 sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (dashboard eksekutif. Definisi dasar metrik ada di Buku 01) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dashboard eksekutif. Definisi dasar metrik ada di Buku 01 diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dashboard eksekutif. Definisi dasar metrik ada di Buku 01 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dashboard eksekutif. Definisi dasar metrik ada di Buku 01 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme dashboard eksekutif. Definisi dasar metrik ada di Buku 01 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, dashboard eksekutif. Definisi dasar metrik ada di Buku 01 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme dashboard eksekutif. Definisi dasar metrik ada di Buku 01 langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dashboard eksekutif. Definisi dasar metrik ada di Buku 01 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme dashboard eksekutif. Definisi dasar metrik ada di Buku 01 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 secara tepat dalam rangkaian teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dashboard eksekutif. Definisi dasar metrik ada di Buku 01 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme dashboard eksekutif. Definisi dasar metrik ada di Buku 01 langkah demi langkah dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dashboard eksekutif. Definisi dasar metrik ada di Buku 01, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (dashboard eksekutif. Definisi dasar metrik ada di Buku 01) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dashboard eksekutif. Definisi dasar metrik ada di Buku 01.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 yang memuat dashboard eksekutif. Definisi dasar metrik ada di Buku 01: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dashboard eksekutif. Definisi dasar metrik ada di Buku 01") dan subbab berikutnya ("Bukti, data, dan contoh pendukung dashboard eksekutif. Definisi dasar metrik ada di Buku 01") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar dashboard eksekutif. Definisi dasar metrik ada di Buku 01" sebagai bekal masuk; tanpa bekal itu, dashboard eksekutif. Definisi dasar metrik ada di Buku 01 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung dashboard eksekutif. Definisi dasar metrik ada di Buku 01", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung dashboard eksekutif. Definisi dasar metrik ada di Buku 01</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 secara tepat dalam rangkaian teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dashboard eksekutif. Definisi dasar metrik ada di Buku 01 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung dashboard eksekutif. Definisi dasar metrik ada di Buku 01 pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — dashboard eksekutif. Definisi dasar metrik ada di Buku 01 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 diambil kasus yang memuat dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lalu dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dashboard eksekutif. Definisi dasar metrik ada di Buku 01 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Ruang subbab sebelumnya ("Mekanisme dashboard eksekutif. Definisi dasar metrik ada di Buku 01 langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme dashboard eksekutif. Definisi dasar metrik ada di Buku 01 langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, dashboard eksekutif. Definisi dasar metrik ada di Buku 01 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 secara tepat dalam rangkaian teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dashboard eksekutif. Definisi dasar metrik ada di Buku 01 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dashboard eksekutif. Definisi dasar metrik ada di Buku 01, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — dashboard eksekutif. Definisi dasar metrik ada di Buku 01 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dashboard eksekutif. Definisi dasar metrik ada di Buku 01.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 yang memuat dashboard eksekutif. Definisi dasar metrik ada di Buku 01: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung dashboard eksekutif. Definisi dasar metrik ada di Buku 01") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dashboard eksekutif. Definisi dasar metrik ada di Buku 01") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung dashboard eksekutif. Definisi dasar metrik ada di Buku 01" sebagai bekal masuk; tanpa bekal itu, dashboard eksekutif. Definisi dasar metrik ada di Buku 01 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan dashboard eksekutif. Definisi dasar metrik ada di Buku 01", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan dashboard eksekutif. Definisi dasar metrik ada di Buku 01</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 secara tepat dalam rangkaian teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Pada akhir subbab, pembaca sanggup membedakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dashboard eksekutif. Definisi dasar metrik ada di Buku 01, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — dashboard eksekutif. Definisi dasar metrik ada di Buku 01 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dashboard eksekutif. Definisi dasar metrik ada di Buku 01.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 yang memuat dashboard eksekutif. Definisi dasar metrik ada di Buku 01: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01") dan subbab berikutnya ("Sintesis sementara mengenai dashboard eksekutif. Definisi dasar metrik ada di Buku 01") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01" sebagai bekal masuk; tanpa bekal itu, dashboard eksekutif. Definisi dasar metrik ada di Buku 01 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai dashboard eksekutif. Definisi dasar metrik ada di Buku 01", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RCM mulai dari fungsi, bukan dari komponen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai dashboard eksekutif. Definisi dasar metrik ada di Buku 01</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard eksekutif. Definisi dasar metrik ada di Buku 01 secara tepat dalam rangkaian teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dashboard eksekutif. Definisi dasar metrik ada di Buku 01 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — dashboard eksekutif. Definisi dasar metrik ada di Buku 01 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dashboard eksekutif. Definisi dasar metrik ada di Buku 01 bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 diambil kasus yang memuat dashboard eksekutif. Definisi dasar metrik ada di Buku 01, lalu dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dashboard eksekutif. Definisi dasar metrik ada di Buku 01 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan dashboard eksekutif. Definisi dasar metrik ada di Buku 01") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan dashboard eksekutif. Definisi dasar metrik ada di Buku 01" sebagai bekal masuk; tanpa bekal itu, dashboard eksekutif. Definisi dasar metrik ada di Buku 01 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait dashboard eksekutif. Definisi dasar metrik ada di Buku 01 dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme di sini KPI, target, dan pelaporan langkah demi langkah; Penerapan di sini KPI, target, dan pelaporan pada kasus nyata; Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan; Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme di sini KPI, target, dan pelaporan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok di sini KPI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme di sini KPI dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini KPI, target, dan pelaporan, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (di sini KPI; target; dan pelaporan) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini KPI, target, dan pelaporan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini KPI, target, dan pelaporan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan yang memuat di sini KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada di sini KPI, target, dan pelaporan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini KPI, target, dan pelaporan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Ruang subbab berikutnya ("Penerapan di sini KPI, target, dan pelaporan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, di sini KPI, target, dan pelaporan meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Ke depan, hasilnya diteruskan ke "Penerapan di sini KPI, target, dan pelaporan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem RCM mulai dari fungsi, bukan dari komponen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada di sini KPI, target, dan pelaporan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan di sini KPI, target, dan pelaporan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai di sini KPI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan di sini KPI dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti di sini KPI, target, dan pelaporan sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — di sini KPI; target; dan pelaporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur di sini KPI, target, dan pelaporan diringkas oleh pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi di sini KPI, target, dan pelaporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus di sini KPI dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada di sini KPI, target, dan pelaporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data di sini KPI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang di sini KPI, target, dan pelaporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Ruang subbab sebelumnya ("Mekanisme di sini KPI, target, dan pelaporan langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme di sini KPI, target, dan pelaporan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil di sini KPI, target, dan pelaporan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada di sini KPI, target, dan pelaporan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini KPI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini KPI dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini KPI, target, dan pelaporan dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — run-to-failure sah untuk mode tanpa konsekuensi serius. Istilah penyusunnya — di sini KPI; target; dan pelaporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini KPI, target, dan pelaporan bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini KPI, target, dan pelaporan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan diambil kasus yang memuat di sini KPI, lalu di sini KPI, target, dan pelaporan dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini KPI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini KPI, target, dan pelaporan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Ruang subbab sebelumnya ("Penerapan di sini KPI, target, dan pelaporan pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan di sini KPI, target, dan pelaporan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan dengan pakem tujuh pertanyaan Moubray menuntun analisis RCM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada di sini KPI, target, dan pelaporan, kekeliruan khas pembaca adalah tertukar antara di sini KPI dan target, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil di sini KPI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang di sini KPI dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: di sini KPI, target, dan pelaporan dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — di sini KPI; target; dan pelaporan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada di sini KPI, target, dan pelaporan bertumpu pada pakem kelompok ini: run-to-failure sah untuk mode tanpa konsekuensi serius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal di sini KPI, target, dan pelaporan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan diambil kasus yang memuat di sini KPI, lalu di sini KPI, target, dan pelaporan dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data di sini KPI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga di sini KPI, target, dan pelaporan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam di sini KPI, target, dan pelaporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam di sini KPI, target, dan pelaporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan di sini KPI, target, dan pelaporan secara tepat dalam rangkaian besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Pada akhir subbab, pembaca sanggup membedakan di sini KPI dari target dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam di sini KPI dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan</li>
    <li>Pokok target pada subbab ini</li>
    <li>Pokok dan pelaporan pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah di sini KPI, target, dan pelaporan, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — di sini KPI; target; dan pelaporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks di sini KPI, target, dan pelaporan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada di sini KPI, target, dan pelaporan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan yang memuat di sini KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada di sini KPI, target, dan pelaporan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada di sini KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada di sini KPI, target, dan pelaporan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang di sini KPI, target, dan pelaporan" sebagai bekal masuk; tanpa bekal itu, di sini KPI, target, dan pelaporan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada di sini KPI, target, dan pelaporan untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada wrench time". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem RCM mulai dari fungsi, bukan dari komponen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Besaran dan hubungan kunci pada wrench time</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian wrench time dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar wrench time; Mekanisme wrench time langkah demi langkah; Bukti, data, dan contoh pendukung wrench time. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada wrench time sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wrench time dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian besaran dan hubungan kunci pada wrench time. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wrench time tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wrench time dalam besaran dan hubungan kunci pada wrench time</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wrench time dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wrench time bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wrench time dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada wrench time diambil kasus yang memuat wrench time, lalu wrench time dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wrench time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wrench time harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada wrench time. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wrench time meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada wrench time. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada wrench time dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian besaran dan hubungan kunci pada wrench time. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wrench time tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada wrench time</li>
    <li>Pokok hubungan dasar wrench time pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem tujuh pertanyaan Moubray menuntun analisis RCM diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada wrench time. Ruang subbab sebelumnya ("Pengertian wrench time dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme wrench time langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wrench time dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme wrench time langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada wrench time ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme wrench time langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian besaran dan hubungan kunci pada wrench time. Pada akhir subbab, pembaca sanggup membedakan wrench time dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada wrench time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme wrench time langkah demi langkah dalam besaran dan hubungan kunci pada wrench time</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — wrench time — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada wrench time, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada wrench time dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar wrench time") dan subbab berikutnya ("Bukti, data, dan contoh pendukung wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada wrench time ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (run-to-failure sah untuk mode tanpa konsekuensi serius); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian besaran dan hubungan kunci pada wrench time. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wrench time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada wrench time</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung wrench time pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — wrench time — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada wrench time. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada wrench time. Ruang subbab sebelumnya ("Mekanisme wrench time langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme wrench time langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian besaran dan hubungan kunci pada wrench time. Pada akhir subbab, pembaca sanggup membedakan wrench time dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada wrench time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang wrench time dalam besaran dan hubungan kunci pada wrench time</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — wrench time — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada wrench time. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada wrench time. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung wrench time") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian besaran dan hubungan kunci pada wrench time. Pada akhir subbab, pembaca sanggup membedakan wrench time dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada wrench time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wrench time dalam besaran dan hubungan kunci pada wrench time</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wrench time sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wrench time diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wrench time pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wrench time dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada wrench time, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wrench time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wrench time dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada wrench time dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang wrench time") dan subbab berikutnya ("Sintesis sementara mengenai wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wrench time sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian besaran dan hubungan kunci pada wrench time. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wrench time tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wrench time dalam besaran dan hubungan kunci pada wrench time</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — wrench time — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada wrench time, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada wrench time. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada wrench time untuk dipakai pada bab berikutnya, "Benchmark dan target realistis". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Benchmark dan target realistis</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui bukti, data, dan contoh pendukung benchmark dan target realistis; Penerapan benchmark dan target realistis pada kasus nyata; Batas keabsahan dan kegagalan model benchmark dan target realistis; Pertanyaan terbuka terkait benchmark dan target realistis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan benchmark dan target realistis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung benchmark dan target realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian benchmark dan target realistis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai benchmark — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam benchmark dan target realistis</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung benchmark pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah benchmark dan target realistis, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — benchmark; target realistis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam benchmark dan target realistis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks benchmark dan target realistis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada benchmark dan target realistis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang benchmark dan target realistis yang memuat benchmark: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada benchmark dan target realistis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada benchmark diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada benchmark dan target realistis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam benchmark dan target realistis. Ruang subbab berikutnya ("Penerapan benchmark dan target realistis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, benchmark dan target realistis meletakkan bekal bagi seluruh rangkaian benchmark dan target realistis. Ke depan, hasilnya diteruskan ke "Penerapan benchmark dan target realistis pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tujuh pertanyaan Moubray menuntun analisis RCM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan benchmark dan target realistis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian benchmark dan target realistis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil benchmark dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan benchmark dalam benchmark dan target realistis</li>
    <li>Pokok target realistis pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti benchmark dan target realistis sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (benchmark; target realistis) diurai lebih dulu, sebab kekeliruan pada benchmark dan target realistis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur benchmark dan target realistis diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi benchmark dan target realistis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus benchmark dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada benchmark dan target realistis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data benchmark yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang benchmark dan target realistis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam benchmark dan target realistis. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung benchmark dan target realistis") dan subbab berikutnya ("Batas keabsahan dan kegagalan model benchmark dan target realistis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung benchmark dan target realistis" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model benchmark dan target realistis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil benchmark dan target realistis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada benchmark dan target realistis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam benchmark dan target realistis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model benchmark dan target realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian benchmark dan target realistis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil benchmark dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam benchmark dan target realistis</li>
    <li>Pokok kegagalan model benchmark pada subbab ini</li>
    <li>Pokok target realistis pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: benchmark dan target realistis dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (benchmark; target realistis) diurai lebih dulu, sebab kekeliruan pada benchmark dan target realistis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada benchmark dan target realistis bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal benchmark dan target realistis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi benchmark dan target realistis diambil kasus yang memuat benchmark, lalu benchmark dan target realistis dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data benchmark dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga benchmark dan target realistis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam benchmark dan target realistis. Ruang subbab sebelumnya ("Penerapan benchmark dan target realistis pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait benchmark dan target realistis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan benchmark dan target realistis pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait benchmark dan target realistis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan benchmark dan target realistis dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait benchmark dan target realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian benchmark dan target realistis. Pada akhir subbab, pembaca sanggup membedakan benchmark dari target realistis dan memilih pendekatan yang tepat untuk masing-masing di dalam benchmark dan target realistis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait benchmark dalam benchmark dan target realistis</li>
    <li>Pokok target realistis pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: benchmark dan target realistis dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Unsur istilah yang menyusunnya (benchmark; target realistis) diurai lebih dulu, sebab kekeliruan pada benchmark dan target realistis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada benchmark dan target realistis bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal benchmark dan target realistis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi benchmark dan target realistis diambil kasus yang memuat benchmark, lalu benchmark dan target realistis dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data benchmark dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga benchmark dan target realistis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam benchmark dan target realistis. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model benchmark dan target realistis") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam benchmark dan target realistis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model benchmark dan target realistis" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam benchmark dan target realistis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan benchmark dan target realistis dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam benchmark dan target realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian benchmark dan target realistis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai benchmark — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam benchmark dalam benchmark dan target realistis</li>
    <li>Pokok target realistis pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: benchmark dan target realistis dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — benchmark; target realistis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di benchmark dan target realistis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada benchmark dan target realistis bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal benchmark dan target realistis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi benchmark dan target realistis diambil kasus yang memuat benchmark, lalu benchmark dan target realistis dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data benchmark dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga benchmark dan target realistis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam benchmark dan target realistis. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait benchmark dan target realistis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait benchmark dan target realistis" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal benchmark dan target realistis untuk dipakai pada bab berikutnya, "Pendalaman: backlog". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan benchmark dan target realistis dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: backlog</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian backlog dan kedudukannya dalam bab ini; Penerapan backlog pada kasus nyata; Salah tafsir yang lazim mengenai backlog; Pertanyaan terbuka terkait backlog. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: backlog sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian backlog dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backlog secara tepat dalam rangkaian pendalaman: backlog. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok backlog tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian backlog dalam pendalaman: backlog</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah backlog, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (backlog) diurai lebih dulu, sebab kekeliruan pada pendalaman: backlog umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks backlog.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada backlog, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: backlog yang memuat backlog: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada backlog baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada backlog diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada backlog, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: backlog. Ruang subbab berikutnya ("Penerapan backlog pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, backlog meletakkan bekal bagi seluruh rangkaian pendalaman: backlog. Ke depan, hasilnya diteruskan ke "Penerapan backlog pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan backlog pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backlog secara tepat dalam rangkaian pendalaman: backlog. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil backlog dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan backlog pada kasus nyata dalam pendalaman: backlog</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah backlog, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — backlog — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: backlog. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks backlog.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada backlog, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: backlog yang memuat backlog: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada backlog baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada backlog diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada backlog, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: backlog. Ruang subbab sebelumnya ("Pengertian backlog dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai backlog") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian backlog dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, backlog kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai backlog", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada backlog ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai backlog</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backlog secara tepat dalam rangkaian pendalaman: backlog. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai backlog — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai backlog dalam pendalaman: backlog</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah backlog, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Pembaca dikenalkan pada kosakata pokoknya — backlog — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: backlog, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks backlog.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada backlog, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: backlog yang memuat backlog: diketahui dan ditanyakan ditulis lebih dulu, pakem tujuh pertanyaan Moubray menuntun analisis RCM diterapkan pada backlog baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada backlog diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada backlog, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: backlog. Ruang subbab sebelumnya ("Penerapan backlog pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait backlog") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan backlog pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, backlog kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait backlog", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada backlog ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (OEE mengukur ketersediaan, kinerja, dan mutu sekaligus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait backlog</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backlog secara tepat dalam rangkaian pendalaman: backlog. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil backlog dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait backlog dalam pendalaman: backlog</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti backlog sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Unsur istilah yang menyusunnya (backlog) diurai lebih dulu, sebab kekeliruan pada pendalaman: backlog umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur backlog diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi backlog pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus backlog dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada backlog, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data backlog yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang backlog dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: backlog dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai backlog") dan subbab berikutnya ("Sejarah singkat pemahaman tentang backlog") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai backlog" sebagai bekal masuk; tanpa bekal itu, backlog kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang backlog", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil backlog sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang backlog</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backlog secara tepat dalam rangkaian pendalaman: backlog. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok backlog tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang backlog dalam pendalaman: backlog</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: backlog dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (backlog) diurai lebih dulu, sebab kekeliruan pada pendalaman: backlog umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada backlog bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal backlog dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: backlog diambil kasus yang memuat backlog, lalu backlog dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data backlog dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga backlog harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: backlog. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait backlog") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait backlog" sebagai bekal masuk; tanpa bekal itu, backlog kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: backlog untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang wrench time". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pendalaman: backlog dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang wrench time</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian wrench time dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung wrench time; Batas keabsahan dan kegagalan model wrench time; Pertanyaan terbuka terkait wrench time. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang wrench time sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wrench time dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian salah tafsir yang lazim tentang wrench time. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wrench time — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wrench time dalam salah tafsir yang lazim tentang wrench time</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang wrench time. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wrench time meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang wrench time. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian salah tafsir yang lazim tentang wrench time. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wrench time dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang wrench time</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung wrench time pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wrench time sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wrench time diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wrench time pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wrench time dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada wrench time, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wrench time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wrench time dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang wrench time. Ruang subbab sebelumnya ("Pengertian wrench time dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wrench time dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wrench time sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian salah tafsir yang lazim tentang wrench time. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wrench time — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang wrench time</li>
    <li>Pokok kegagalan model wrench time pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wrench time sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Unsur istilah yang menyusunnya (wrench time) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang wrench time umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wrench time diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wrench time pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wrench time dari awal sampai akhir: rumusan soal, penerapan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding pada wrench time, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wrench time yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wrench time dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang wrench time. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung wrench time") dan subbab berikutnya ("Pertanyaan terbuka terkait wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem RCM mulai dari fungsi, bukan dari komponen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wrench time sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian salah tafsir yang lazim tentang wrench time. Pada akhir subbab, pembaca sanggup membedakan wrench time dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang wrench time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait wrench time dalam salah tafsir yang lazim tentang wrench time</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wrench time, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — wrench time — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang wrench time. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wrench time.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wrench time, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang wrench time yang memuat wrench time: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada wrench time baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wrench time diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wrench time, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang wrench time dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model wrench time") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam wrench time", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam wrench time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wrench time secara tepat dalam rangkaian salah tafsir yang lazim tentang wrench time. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wrench time tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wrench time dalam salah tafsir yang lazim tentang wrench time</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wrench time dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — wrench time — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang wrench time. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wrench time bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wrench time dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang wrench time diambil kasus yang memuat wrench time, lalu wrench time dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wrench time dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wrench time harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang wrench time. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait wrench time") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait wrench time" sebagai bekal masuk; tanpa bekal itu, wrench time kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang wrench time untuk dipakai pada bab berikutnya, "Teknik analisis terkait availability". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang wrench time dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Teknik analisis terkait availability</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian availability dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar availability; Mekanisme availability langkah demi langkah; Bukti, data, dan contoh pendukung availability. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait availability sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian availability dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan availability secara tepat dalam rangkaian teknik analisis terkait availability. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai availability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian availability dalam teknik analisis terkait availability</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: availability dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — availability — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait availability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada availability bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal availability dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait availability diambil kasus yang memuat availability, lalu availability dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data availability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga availability harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait availability dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar availability") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, availability meletakkan bekal bagi seluruh rangkaian teknik analisis terkait availability. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar availability", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait availability dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar availability</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan availability secara tepat dalam rangkaian teknik analisis terkait availability. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai availability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait availability</li>
    <li>Pokok hubungan dasar availability pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti availability sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — availability — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait availability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur availability diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi availability pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus availability dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada availability, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data availability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang availability dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait availability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian availability dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme availability langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian availability dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, availability kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme availability langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem RCM mulai dari fungsi, bukan dari komponen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil availability sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada availability rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait availability. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perawatan intrusif berlebih justru dapat memicu cacat baru, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme availability langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan availability secara tepat dalam rangkaian teknik analisis terkait availability. Pada akhir subbab, pembaca sanggup membedakan availability dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait availability.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme availability langkah demi langkah dalam teknik analisis terkait availability</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti availability sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — availability — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait availability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur availability diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi availability pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus availability dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada availability, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data availability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang availability dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait availability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar availability") dan subbab berikutnya ("Bukti, data, dan contoh pendukung availability") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar availability" sebagai bekal masuk; tanpa bekal itu, availability kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung availability", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem RCM mulai dari fungsi, bukan dari komponen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil availability sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada availability rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait availability. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung availability</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan availability secara tepat dalam rangkaian teknik analisis terkait availability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil availability dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait availability</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung availability pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: availability dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — availability — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait availability, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada availability bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal availability dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait availability diambil kasus yang memuat availability, lalu availability dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data availability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga availability harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait availability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme availability langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai availability") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme availability langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, availability kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai availability", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait availability dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai availability</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan availability secara tepat dalam rangkaian teknik analisis terkait availability. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok availability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai availability dalam teknik analisis terkait availability</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah availability, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — availability — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait availability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks availability.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada availability, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait availability yang memuat availability: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada availability baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada availability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada availability, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait availability dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung availability") dan subbab berikutnya ("Sejarah singkat pemahaman tentang availability") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung availability" sebagai bekal masuk; tanpa bekal itu, availability kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang availability", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada availability ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RCM mulai dari fungsi, bukan dari komponen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang availability</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan availability secara tepat dalam rangkaian teknik analisis terkait availability. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil availability dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang availability dalam teknik analisis terkait availability</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah availability, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — availability — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait availability. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks availability.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada availability, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait availability yang memuat availability: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada availability baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada availability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada availability, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait availability. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai availability") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai availability" sebagai bekal masuk; tanpa bekal itu, availability kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait availability untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti; Bukti, data, dan contoh pendukung definisi operasional schedule compliance dan backlog mengikuti; Penerapan definisi operasional schedule compliance dan backlog mengikuti pada kasus nyata; Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil definisi operasional schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti</li>
    <li>Pokok hubungan dasar definisi operasional schedule compliance pada subbab ini</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti definisi operasional schedule compliance dan backlog mengikuti sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: run-to-failure sah untuk mode tanpa konsekuensi serius. Unsur istilah yang menyusunnya (definisi operasional schedule compliance; backlog mengikuti) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur definisi operasional schedule compliance dan backlog mengikuti diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi definisi operasional schedule compliance dan backlog mengikuti pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus definisi operasional schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada definisi operasional schedule compliance dan backlog mengikuti, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data definisi operasional schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang definisi operasional schedule compliance dan backlog mengikuti dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, definisi operasional schedule compliance dan backlog mengikuti meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung definisi operasional schedule compliance dan backlog mengikuti", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil definisi operasional schedule compliance dan backlog mengikuti sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada definisi operasional schedule compliance dan backlog mengikuti rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RCM mulai dari fungsi, bukan dari komponen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil definisi operasional schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung definisi operasional schedule compliance pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: definisi operasional schedule compliance dan backlog mengikuti dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — RCM mulai dari fungsi, bukan dari komponen. Unsur istilah yang menyusunnya (definisi operasional schedule compliance; backlog mengikuti) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada definisi operasional schedule compliance dan backlog mengikuti bertumpu pada pakem kelompok ini: run-to-failure sah untuk mode tanpa konsekuensi serius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal definisi operasional schedule compliance dan backlog mengikuti dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti diambil kasus yang memuat definisi operasional schedule compliance, lalu definisi operasional schedule compliance dan backlog mengikuti dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data definisi operasional schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga definisi operasional schedule compliance dan backlog mengikuti harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti") dan subbab berikutnya ("Penerapan definisi operasional schedule compliance dan backlog mengikuti pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar definisi operasional schedule compliance dan backlog mengikuti" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan definisi operasional schedule compliance dan backlog mengikuti pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada definisi operasional schedule compliance dan backlog mengikuti, kekeliruan khas pembaca adalah tertukar antara definisi operasional schedule compliance dan backlog mengikuti, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan definisi operasional schedule compliance dan backlog mengikuti pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok definisi operasional schedule compliance tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan definisi operasional schedule compliance dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti</li>
    <li>Pokok backlog mengikuti pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti definisi operasional schedule compliance dan backlog mengikuti sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: run-to-failure sah untuk mode tanpa konsekuensi serius. Istilah penyusunnya — definisi operasional schedule compliance; backlog mengikuti — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur definisi operasional schedule compliance dan backlog mengikuti diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi definisi operasional schedule compliance dan backlog mengikuti pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus definisi operasional schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada definisi operasional schedule compliance dan backlog mengikuti, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data definisi operasional schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang definisi operasional schedule compliance dan backlog mengikuti dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung definisi operasional schedule compliance dan backlog mengikuti") dan subbab berikutnya ("Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung definisi operasional schedule compliance dan backlog mengikuti" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil definisi operasional schedule compliance dan backlog mengikuti sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada definisi operasional schedule compliance dan backlog mengikuti rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Pada akhir subbab, pembaca sanggup membedakan definisi operasional schedule compliance dari backlog mengikuti dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai definisi operasional schedule compliance dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah definisi operasional schedule compliance dan backlog mengikuti, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: run-to-failure sah untuk mode tanpa konsekuensi serius. Istilah penyusunnya — definisi operasional schedule compliance; backlog mengikuti — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks definisi operasional schedule compliance dan backlog mengikuti.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada definisi operasional schedule compliance dan backlog mengikuti, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti yang memuat definisi operasional schedule compliance: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada definisi operasional schedule compliance dan backlog mengikuti baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada definisi operasional schedule compliance diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada definisi operasional schedule compliance dan backlog mengikuti, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan definisi operasional schedule compliance dan backlog mengikuti pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan definisi operasional schedule compliance dan backlog mengikuti pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan definisi operasional schedule compliance dan backlog mengikuti", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada definisi operasional schedule compliance dan backlog mengikuti ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RCM mulai dari fungsi, bukan dari komponen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Pada akhir subbab, pembaca sanggup membedakan definisi operasional schedule compliance dari backlog mengikuti dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan definisi operasional schedule compliance dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: definisi operasional schedule compliance dan backlog mengikuti dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (definisi operasional schedule compliance; backlog mengikuti) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada definisi operasional schedule compliance dan backlog mengikuti bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal definisi operasional schedule compliance dan backlog mengikuti dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti diambil kasus yang memuat definisi operasional schedule compliance, lalu definisi operasional schedule compliance dan backlog mengikuti dikerjakan mengikuti pakem perawatan intrusif berlebih justru dapat memicu cacat baru sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data definisi operasional schedule compliance dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga definisi operasional schedule compliance dan backlog mengikuti harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai definisi operasional schedule compliance dan backlog mengikuti" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam definisi operasional schedule compliance dan backlog mengikuti", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada definisi operasional schedule compliance dan backlog mengikuti, kekeliruan khas pembaca adalah tertukar antara definisi operasional schedule compliance dan backlog mengikuti, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil definisi operasional schedule compliance dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam definisi operasional schedule compliance dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti definisi operasional schedule compliance dan backlog mengikuti sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — definisi operasional schedule compliance; backlog mengikuti — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur definisi operasional schedule compliance dan backlog mengikuti diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi definisi operasional schedule compliance dan backlog mengikuti pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus definisi operasional schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada definisi operasional schedule compliance dan backlog mengikuti, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data definisi operasional schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang definisi operasional schedule compliance dan backlog mengikuti dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan definisi operasional schedule compliance dan backlog mengikuti") dan subbab berikutnya ("Sintesis sementara mengenai definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan definisi operasional schedule compliance dan backlog mengikuti" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai definisi operasional schedule compliance dan backlog mengikuti", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil definisi operasional schedule compliance dan backlog mengikuti sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada definisi operasional schedule compliance dan backlog mengikuti rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai definisi operasional schedule compliance dan backlog mengikuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan definisi operasional schedule compliance dan backlog mengikuti secara tepat dalam rangkaian perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai definisi operasional schedule compliance — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai definisi operasional schedule compliance dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti</li>
    <li>Pokok backlog mengikuti pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti definisi operasional schedule compliance dan backlog mengikuti sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Pembaca dikenalkan pada kosakata pokoknya — definisi operasional schedule compliance; backlog mengikuti — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur definisi operasional schedule compliance dan backlog mengikuti diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi definisi operasional schedule compliance dan backlog mengikuti pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus definisi operasional schedule compliance dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada definisi operasional schedule compliance dan backlog mengikuti, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data definisi operasional schedule compliance yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang definisi operasional schedule compliance dan backlog mengikuti dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam definisi operasional schedule compliance dan backlog mengikuti") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam definisi operasional schedule compliance dan backlog mengikuti" sebagai bekal masuk; tanpa bekal itu, definisi operasional schedule compliance dan backlog mengikuti kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang benchmark dan target realistis". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil definisi operasional schedule compliance dan backlog mengikuti sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada definisi operasional schedule compliance dan backlog mengikuti rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami definisi operasional schedule compliance dan backlog mengikuti. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tujuh pertanyaan Moubray menuntun analisis RCM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Salah tafsir yang lazim tentang benchmark dan target realistis</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar benchmark dan target realistis; Mekanisme benchmark dan target realistis langkah demi langkah; Penerapan benchmark dan target realistis pada kasus nyata; Batas keabsahan dan kegagalan model benchmark dan target realistis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang benchmark dan target realistis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar benchmark dan target realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian salah tafsir yang lazim tentang benchmark dan target realistis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil benchmark dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang benchmark dan target realistis</li>
    <li>Pokok hubungan dasar benchmark pada subbab ini</li>
    <li>Pokok target realistis pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti benchmark dan target realistis sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — benchmark; target realistis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur benchmark dan target realistis diringkas oleh pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi benchmark dan target realistis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus benchmark dari awal sampai akhir: rumusan soal, penerapan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding pada benchmark dan target realistis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data benchmark yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang benchmark dan target realistis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang benchmark dan target realistis dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme benchmark dan target realistis langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, benchmark dan target realistis meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang benchmark dan target realistis. Ke depan, hasilnya diteruskan ke "Mekanisme benchmark dan target realistis langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil benchmark dan target realistis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada benchmark dan target realistis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme benchmark dan target realistis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian salah tafsir yang lazim tentang benchmark dan target realistis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai benchmark — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme benchmark dalam salah tafsir yang lazim tentang benchmark dan target realistis</li>
    <li>Pokok target realistis langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah benchmark dan target realistis, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — benchmark; target realistis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks benchmark dan target realistis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada benchmark dan target realistis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang benchmark dan target realistis yang memuat benchmark: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada benchmark dan target realistis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada benchmark diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada benchmark dan target realistis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar benchmark dan target realistis") dan subbab berikutnya ("Penerapan benchmark dan target realistis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar benchmark dan target realistis" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan benchmark dan target realistis pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tujuh pertanyaan Moubray menuntun analisis RCM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada benchmark dan target realistis ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RCM mulai dari fungsi, bukan dari komponen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan benchmark dan target realistis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian salah tafsir yang lazim tentang benchmark dan target realistis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil benchmark dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan benchmark dalam salah tafsir yang lazim tentang benchmark dan target realistis</li>
    <li>Pokok target realistis pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: benchmark dan target realistis dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — RCM mulai dari fungsi, bukan dari komponen. Istilah penyusunnya — benchmark; target realistis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada benchmark dan target realistis bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal benchmark dan target realistis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang benchmark dan target realistis diambil kasus yang memuat benchmark, lalu benchmark dan target realistis dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data benchmark dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga benchmark dan target realistis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang benchmark dan target realistis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme benchmark dan target realistis langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model benchmark dan target realistis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme benchmark dan target realistis langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model benchmark dan target realistis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang benchmark dan target realistis dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada benchmark dan target realistis, kekeliruan khas pembaca adalah tertukar antara benchmark dan target realistis, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model benchmark dan target realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian salah tafsir yang lazim tentang benchmark dan target realistis. Pada akhir subbab, pembaca sanggup membedakan benchmark dari target realistis dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang benchmark dan target realistis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang benchmark dan target realistis</li>
    <li>Pokok kegagalan model benchmark pada subbab ini</li>
    <li>Pokok target realistis pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti benchmark dan target realistis sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — benchmark; target realistis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang benchmark dan target realistis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur benchmark dan target realistis diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi benchmark dan target realistis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus benchmark dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada benchmark dan target realistis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data benchmark yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang benchmark dan target realistis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Ruang subbab sebelumnya ("Penerapan benchmark dan target realistis pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan benchmark dan target realistis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan benchmark dan target realistis pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan benchmark dan target realistis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil benchmark dan target realistis sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan benchmark dan target realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian salah tafsir yang lazim tentang benchmark dan target realistis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok benchmark tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan benchmark dalam salah tafsir yang lazim tentang benchmark dan target realistis</li>
    <li>Pokok target realistis pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti benchmark dan target realistis sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — benchmark; target realistis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur benchmark dan target realistis diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi benchmark dan target realistis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus benchmark dari awal sampai akhir: rumusan soal, penerapan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding pada benchmark dan target realistis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data benchmark yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang benchmark dan target realistis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang benchmark dan target realistis. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model benchmark dan target realistis") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam benchmark dan target realistis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model benchmark dan target realistis" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam benchmark dan target realistis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil benchmark dan target realistis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada benchmark dan target realistis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam benchmark dan target realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan benchmark dan target realistis secara tepat dalam rangkaian salah tafsir yang lazim tentang benchmark dan target realistis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok benchmark tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam benchmark dalam salah tafsir yang lazim tentang benchmark dan target realistis</li>
    <li>Pokok target realistis pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: benchmark dan target realistis dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (benchmark; target realistis) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang benchmark dan target realistis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada benchmark dan target realistis bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal benchmark dan target realistis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang benchmark dan target realistis diambil kasus yang memuat benchmark, lalu benchmark dan target realistis dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data benchmark dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga benchmark dan target realistis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang benchmark dan target realistis. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan benchmark dan target realistis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan benchmark dan target realistis" sebagai bekal masuk; tanpa bekal itu, benchmark dan target realistis kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang benchmark dan target realistis untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang benchmark dan target realistis dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "KPI Perawatan: MTBF, MTTR, dan OEE" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perawatan intrusif berlebih justru dapat memicu cacat baru); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem RCM mulai dari fungsi, bukan dari komponen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tujuh pertanyaan Moubray menuntun analisis RCM); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: KPI Perawatan: MTBF, MTTR, dan OEE. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Manajemen Perawatan dan RCM. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
