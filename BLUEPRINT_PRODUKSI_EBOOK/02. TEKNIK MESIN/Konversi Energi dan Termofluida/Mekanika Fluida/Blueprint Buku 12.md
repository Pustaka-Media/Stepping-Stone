<h1>Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> Fluida nyata: fluida non-Newtonian (Bingham, shear-thinning/thickening) — reologi pengantar; aliran dua fasa (gas–cair, cair–padat) pengantar; fluidisasi; pencampuran pengantar; computational fluid dynamics (CFD) — diskritisasi, mesh, kondisi batas, turbulence model (RANS k-ε) pengantar, validasi hasil, dan keterbatasannya; metode beda hingga untuk konduksi dan analisis stabilitasnya ada di Buku 46 (Konversi Energi dan Termofluida). TIDAK membahas reologi polimer penuh (milik Buku 73 — Sifat dan Perilaku Polimer: Tg, Tm, dan Viscoelasticity (Material dan Metalurgi)), tidak membahas teori turbulensi mendalam (belum dialokasikan — kandidat buku baru), dan tidak membahas optimasi aerodinamis penuh (belum dialokasikan — kandidat buku baru)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dengan pakem kavitasi: gelembung uap runtuh mengikis permukaan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar pencampuran pengantar". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kavitasi: gelembung uap runtuh mengikis permukaan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pertanyaan terbuka seputar pencampuran pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui besaran penentu dan hubungan dasar pencampuran pengantar; Batas keabsahan dan kegagalan model pencampuran pengantar; Pertanyaan terbuka terkait pencampuran pengantar; Sejarah singkat pemahaman tentang pencampuran pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar pencampuran pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar pencampuran pengantar</li>
    <li>Pokok hubungan dasar pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: kavitasi: gelembung uap runtuh mengikis permukaan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem Bernoulli ditambah head loss untuk fluida nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pencampuran pengantar meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar pencampuran pengantar. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar pencampuran pengantar dengan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pencampuran pengantar, kekeliruan khas pembaca adalah tertukar antara pencampuran pengantar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar pencampuran pengantar</li>
    <li>Pokok kegagalan model pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — lapisan batas memisah di gradien tekanan melawan. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pencampuran pengantar") dan subbab berikutnya ("Pertanyaan terbuka terkait pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar pencampuran pengantar dengan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pencampuran pengantar dalam pertanyaan terbuka seputar pencampuran pengantar</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem Bernoulli ditambah head loss untuk fluida nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar pencampuran pengantar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pencampuran pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar pencampuran pengantar dengan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pencampuran pengantar dalam pertanyaan terbuka seputar pencampuran pengantar</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pencampuran pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Bernoulli ditambah head loss untuk fluida nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pencampuran pengantar dalam pertanyaan terbuka seputar pencampuran pengantar</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kavitasi: gelembung uap runtuh mengikis permukaan. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar pencampuran pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") dan subbab berikutnya ("Sintesis sementara mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar pencampuran pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pencampuran pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pencampuran pengantar dalam pertanyaan terbuka seputar pencampuran pengantar</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem lapisan batas memisah di gradien tekanan melawan pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar pencampuran pengantar untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan fluidisasi". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Contoh penerapan gagasan fluidisasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui besaran penentu dan hubungan dasar fluidisasi; Mekanisme fluidisasi langkah demi langkah; Penerapan fluidisasi pada kasus nyata; Pertanyaan terbuka terkait fluidisasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan fluidisasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian contoh penerapan gagasan fluidisasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluidisasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan fluidisasi</li>
    <li>Pokok hubungan dasar fluidisasi pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluidisasi sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (fluidisasi) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan fluidisasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluidisasi diringkas oleh pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluidisasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluidisasi dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada fluidisasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluidisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluidisasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan fluidisasi. Ruang subbab berikutnya ("Mekanisme fluidisasi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluidisasi meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan fluidisasi. Ke depan, hasilnya diteruskan ke "Mekanisme fluidisasi langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluidisasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fluidisasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan fluidisasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme fluidisasi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian contoh penerapan gagasan fluidisasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluidisasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fluidisasi langkah demi langkah dalam contoh penerapan gagasan fluidisasi</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluidisasi dipahami mengikuti pakem kelompok Mekanika Fluida — Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Unsur istilah yang menyusunnya (fluidisasi) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan fluidisasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluidisasi bertumpu pada pakem kelompok ini: lapisan batas memisah di gradien tekanan melawan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluidisasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan fluidisasi diambil kasus yang memuat fluidisasi, lalu fluidisasi dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluidisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluidisasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan fluidisasi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fluidisasi") dan subbab berikutnya ("Penerapan fluidisasi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fluidisasi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan fluidisasi dengan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fluidisasi, kekeliruan khas pembaca adalah tertukar antara fluidisasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan fluidisasi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian contoh penerapan gagasan fluidisasi. Pada akhir subbab, pembaca sanggup membedakan fluidisasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan fluidisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fluidisasi pada kasus nyata dalam contoh penerapan gagasan fluidisasi</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluidisasi sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — fluidisasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan fluidisasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluidisasi diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluidisasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluidisasi dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli ditambah head loss untuk fluida nyata pada fluidisasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluidisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluidisasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan fluidisasi. Ruang subbab sebelumnya ("Mekanisme fluidisasi langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme fluidisasi langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kavitasi: gelembung uap runtuh mengikis permukaan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluidisasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fluidisasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan fluidisasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem lapisan batas memisah di gradien tekanan melawan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian contoh penerapan gagasan fluidisasi. Pada akhir subbab, pembaca sanggup membedakan fluidisasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan fluidisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fluidisasi dalam contoh penerapan gagasan fluidisasi</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluidisasi, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — fluidisasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan fluidisasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluidisasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluidisasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan fluidisasi yang memuat fluidisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada fluidisasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluidisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluidisasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan fluidisasi. Ruang subbab sebelumnya ("Penerapan fluidisasi pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fluidisasi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Bernoulli ditambah head loss untuk fluida nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian contoh penerapan gagasan fluidisasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluidisasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fluidisasi dalam contoh penerapan gagasan fluidisasi</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluidisasi dipahami mengikuti pakem kelompok Mekanika Fluida — Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — fluidisasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan fluidisasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluidisasi bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluidisasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan fluidisasi diambil kasus yang memuat fluidisasi, lalu fluidisasi dikerjakan mengikuti pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluidisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluidisasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan fluidisasi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fluidisasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan fluidisasi dengan pakem kavitasi: gelembung uap runtuh mengikis permukaan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fluidisasi, kekeliruan khas pembaca adalah tertukar antara fluidisasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian contoh penerapan gagasan fluidisasi. Pada akhir subbab, pembaca sanggup membedakan fluidisasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan fluidisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fluidisasi dalam contoh penerapan gagasan fluidisasi</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; kerangka kerja terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluidisasi sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Unsur istilah yang menyusunnya (fluidisasi) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan fluidisasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluidisasi diringkas oleh pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluidisasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluidisasi dari awal sampai akhir: rumusan soal, penerapan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak pada fluidisasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluidisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluidisasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan fluidisasi. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fluidisasi") dan subbab berikutnya ("Sintesis sementara mengenai fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluidisasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian contoh penerapan gagasan fluidisasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluidisasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fluidisasi dalam contoh penerapan gagasan fluidisasi</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluidisasi, dibaca persis dalam pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Pembaca dikenalkan pada kosakata pokoknya — fluidisasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan fluidisasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluidisasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluidisasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan fluidisasi yang memuat fluidisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada fluidisasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluidisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluidisasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan fluidisasi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan fluidisasi untuk dipakai pada bab berikutnya, "Teknik analisis terkait fluidisasi". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Bernoulli ditambah head loss untuk fluida nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik analisis terkait fluidisasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui batas keabsahan dan kegagalan model fluidisasi; Pertanyaan terbuka terkait fluidisasi; Sejarah singkat pemahaman tentang fluidisasi; Teknik pengukuran yang terkait dengan fluidisasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait fluidisasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian teknik analisis terkait fluidisasi. Pada akhir subbab, pembaca sanggup membedakan fluidisasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait fluidisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait fluidisasi</li>
    <li>Pokok kegagalan model fluidisasi pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluidisasi dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — fluidisasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait fluidisasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluidisasi bertumpu pada pakem kelompok ini: kavitasi: gelembung uap runtuh mengikis permukaan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluidisasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait fluidisasi diambil kasus yang memuat fluidisasi, lalu fluidisasi dikerjakan mengikuti pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluidisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluidisasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fluidisasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Pertanyaan terbuka terkait fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluidisasi meletakkan bekal bagi seluruh rangkaian teknik analisis terkait fluidisasi. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan teknik analisis terkait fluidisasi dengan pakem Bernoulli ditambah head loss untuk fluida nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian teknik analisis terkait fluidisasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluidisasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fluidisasi dalam teknik analisis terkait fluidisasi</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; dimensi hitung terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluidisasi, dibaca persis dalam pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Unsur istilah yang menyusunnya (fluidisasi) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait fluidisasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluidisasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluidisasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait fluidisasi yang memuat fluidisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada fluidisasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluidisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluidisasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait fluidisasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fluidisasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Bernoulli ditambah head loss untuk fluida nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian teknik analisis terkait fluidisasi. Pada akhir subbab, pembaca sanggup membedakan fluidisasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait fluidisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fluidisasi dalam teknik analisis terkait fluidisasi</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluidisasi, dibaca persis dalam pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Istilah penyusunnya — fluidisasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait fluidisasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluidisasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluidisasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait fluidisasi yang memuat fluidisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada fluidisasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluidisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluidisasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fluidisasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fluidisasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian teknik analisis terkait fluidisasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluidisasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fluidisasi dalam teknik analisis terkait fluidisasi</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluidisasi, dibaca persis dalam pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Unsur istilah yang menyusunnya (fluidisasi) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait fluidisasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluidisasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluidisasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait fluidisasi yang memuat fluidisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa diterapkan pada fluidisasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluidisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluidisasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait fluidisasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fluidisasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fluidisasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian teknik analisis terkait fluidisasi. Pada akhir subbab, pembaca sanggup membedakan fluidisasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait fluidisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fluidisasi dalam teknik analisis terkait fluidisasi</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluidisasi sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kavitasi: gelembung uap runtuh mengikis permukaan. Unsur istilah yang menyusunnya (fluidisasi) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait fluidisasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluidisasi diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluidisasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluidisasi dari awal sampai akhir: rumusan soal, penerapan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 pada fluidisasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluidisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluidisasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait fluidisasi. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait fluidisasi untuk dipakai pada bab berikutnya, "Model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluidisasi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian fluida nyata: fluida non-Newtonian (Bingham dan kedudukannya dalam bab ini; Penerapan fluida nyata: fluida non-Newtonian (Bingham pada kasus nyata; Batas keabsahan dan kegagalan model fluida nyata: fluida non-Newtonian (Bingham; Sejarah singkat pemahaman tentang fluida nyata: fluida non-Newtonian (Bingham. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fluida nyata: fluida non-Newtonian (Bingham dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluida nyata: fluida non-Newtonian (Bingham secara tepat dalam rangkaian model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Pada akhir subbab, pembaca sanggup membedakan fluida nyata: fluida non-Newtonian (Bingham dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fluida nyata: fluida non-Newtonian (Bingham dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; dimensi hitung terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluida nyata: fluida non-Newtonian (Bingham dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — fluida nyata: fluida non-Newtonian (Bingham — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluida nyata: fluida non-Newtonian (Bingham bertumpu pada pakem kelompok ini: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluida nyata: fluida non-Newtonian (Bingham dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham diambil kasus yang memuat fluida nyata: fluida non-Newtonian (Bingham, lalu fluida nyata: fluida non-Newtonian (Bingham dikerjakan mengikuti pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluida nyata: fluida non-Newtonian (Bingham dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluida nyata: fluida non-Newtonian (Bingham harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan fluida nyata: fluida non-Newtonian (Bingham pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluida nyata: fluida non-Newtonian (Bingham meletakkan bekal bagi seluruh rangkaian model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Ke depan, hasilnya diteruskan ke "Penerapan fluida nyata: fluida non-Newtonian (Bingham pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham dengan pakem kavitasi: gelembung uap runtuh mengikis permukaan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan fluida nyata: fluida non-Newtonian (Bingham pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluida nyata: fluida non-Newtonian (Bingham secara tepat dalam rangkaian model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluida nyata: fluida non-Newtonian (Bingham tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fluida nyata: fluida non-Newtonian (Bingham pada kasus nyata dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluida nyata: fluida non-Newtonian (Bingham dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — fluida nyata: fluida non-Newtonian (Bingham — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluida nyata: fluida non-Newtonian (Bingham bertumpu pada pakem kelompok ini: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluida nyata: fluida non-Newtonian (Bingham dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham diambil kasus yang memuat fluida nyata: fluida non-Newtonian (Bingham, lalu fluida nyata: fluida non-Newtonian (Bingham dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluida nyata: fluida non-Newtonian (Bingham dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluida nyata: fluida non-Newtonian (Bingham harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian fluida nyata: fluida non-Newtonian (Bingham dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fluida nyata: fluida non-Newtonian (Bingham") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fluida nyata: fluida non-Newtonian (Bingham dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fluida nyata: fluida non-Newtonian (Bingham kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fluida nyata: fluida non-Newtonian (Bingham", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fluida nyata: fluida non-Newtonian (Bingham, kekeliruan khas pembaca adalah tertukar antara fluida nyata: fluida non-Newtonian (Bingham dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model fluida nyata: fluida non-Newtonian (Bingham</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluida nyata: fluida non-Newtonian (Bingham secara tepat dalam rangkaian model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluida nyata: fluida non-Newtonian (Bingham dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham</li>
    <li>Pokok kegagalan model fluida nyata: fluida non-Newtonian (Bingham pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluida nyata: fluida non-Newtonian (Bingham, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Unsur istilah yang menyusunnya (fluida nyata: fluida non-Newtonian (Bingham) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluida nyata: fluida non-Newtonian (Bingham.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluida nyata: fluida non-Newtonian (Bingham, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham yang memuat fluida nyata: fluida non-Newtonian (Bingham: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada fluida nyata: fluida non-Newtonian (Bingham baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluida nyata: fluida non-Newtonian (Bingham diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluida nyata: fluida non-Newtonian (Bingham, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fluida nyata: fluida non-Newtonian (Bingham pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fluida nyata: fluida non-Newtonian (Bingham") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fluida nyata: fluida non-Newtonian (Bingham pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fluida nyata: fluida non-Newtonian (Bingham kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fluida nyata: fluida non-Newtonian (Bingham", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kavitasi: gelembung uap runtuh mengikis permukaan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang fluida nyata: fluida non-Newtonian (Bingham</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluida nyata: fluida non-Newtonian (Bingham secara tepat dalam rangkaian model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluida nyata: fluida non-Newtonian (Bingham dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fluida nyata: fluida non-Newtonian (Bingham dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluida nyata: fluida non-Newtonian (Bingham dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Unsur istilah yang menyusunnya (fluida nyata: fluida non-Newtonian (Bingham) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluida nyata: fluida non-Newtonian (Bingham bertumpu pada pakem kelompok ini: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluida nyata: fluida non-Newtonian (Bingham dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham diambil kasus yang memuat fluida nyata: fluida non-Newtonian (Bingham, lalu fluida nyata: fluida non-Newtonian (Bingham dikerjakan mengikuti pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluida nyata: fluida non-Newtonian (Bingham dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluida nyata: fluida non-Newtonian (Bingham harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fluida nyata: fluida non-Newtonian (Bingham") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fluida nyata: fluida non-Newtonian (Bingham") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fluida nyata: fluida non-Newtonian (Bingham" sebagai bekal masuk; tanpa bekal itu, fluida nyata: fluida non-Newtonian (Bingham kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fluida nyata: fluida non-Newtonian (Bingham", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham dengan pakem kavitasi: gelembung uap runtuh mengikis permukaan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fluida nyata: fluida non-Newtonian (Bingham</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluida nyata: fluida non-Newtonian (Bingham secara tepat dalam rangkaian model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Pada akhir subbab, pembaca sanggup membedakan fluida nyata: fluida non-Newtonian (Bingham dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fluida nyata: fluida non-Newtonian (Bingham dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluida nyata: fluida non-Newtonian (Bingham dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — fluida nyata: fluida non-Newtonian (Bingham — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluida nyata: fluida non-Newtonian (Bingham bertumpu pada pakem kelompok ini: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluida nyata: fluida non-Newtonian (Bingham dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham diambil kasus yang memuat fluida nyata: fluida non-Newtonian (Bingham, lalu fluida nyata: fluida non-Newtonian (Bingham dikerjakan mengikuti pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluida nyata: fluida non-Newtonian (Bingham dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluida nyata: fluida non-Newtonian (Bingham harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fluida nyata: fluida non-Newtonian (Bingham") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fluida nyata: fluida non-Newtonian (Bingham" sebagai bekal masuk; tanpa bekal itu, fluida nyata: fluida non-Newtonian (Bingham kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham untuk dipakai pada bab berikutnya, "Keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk fluida nyata: fluida non-Newtonian (Bingham dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah; Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya; Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya; Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode beda hingga untuk konduksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode beda hingga untuk konduksi dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini</li>
    <li>Pokok analisis stabilitasnya langkah demi langkah pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode beda hingga untuk konduksi dan analisis stabilitasnya dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode beda hingga untuk konduksi dan analisis stabilitasnya bertumpu pada pakem kelompok ini: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode beda hingga untuk konduksi dan analisis stabilitasnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini diambil kasus yang memuat metode beda hingga untuk konduksi, lalu metode beda hingga untuk konduksi dan analisis stabilitasnya dikerjakan mengikuti pakem lapisan batas memisah di gradien tekanan melawan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode beda hingga untuk konduksi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode beda hingga untuk konduksi dan analisis stabilitasnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode beda hingga untuk konduksi dan analisis stabilitasnya meletakkan bekal bagi seluruh rangkaian keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini dengan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode beda hingga untuk konduksi dan analisis stabilitasnya, kekeliruan khas pembaca adalah tertukar antara metode beda hingga untuk konduksi dan analisis stabilitasnya, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode beda hingga untuk konduksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model metode beda hingga untuk konduksi pada subbab ini</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli ditambah head loss untuk fluida nyata diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metode beda hingga untuk konduksi dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kavitasi: gelembung uap runtuh mengikis permukaan. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan metode beda hingga untuk konduksi dari analisis stabilitasnya dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui besaran penentu dan hubungan dasar aliran dua fasa (gas–cair, cair–padat) pengantar; Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah; Penerapan aliran dua fasa (gas–cair, cair–padat) pengantar pada kasus nyata; Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliran dua fasa (gas–cair tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok hubungan dasar aliran dua fasa (gas–cair pada subbab ini</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — aliran dua fasa (gas–cair; cair–padat) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem kavitasi: gelembung uap runtuh mengikis permukaan diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab berikutnya ("Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aliran dua fasa (gas–cair, cair–padat) pengantar meletakkan bekal bagi seluruh rangkaian model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Ke depan, hasilnya diteruskan ke "Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aliran dua fasa (gas–cair, cair–padat) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli ditambah head loss untuk fluida nyata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliran dua fasa (gas–cair dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aliran dua fasa (gas–cair dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; kerangka kerja terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — aliran dua fasa (gas–cair; cair–padat) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli ditambah head loss untuk fluida nyata diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aliran dua fasa (gas–cair, cair–padat) pengantar") dan subbab berikutnya ("Penerapan aliran dua fasa (gas–cair, cair–padat) pengantar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aliran dua fasa (gas–cair, cair–padat) pengantar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kavitasi: gelembung uap runtuh mengikis permukaan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aliran dua fasa (gas–cair, cair–padat) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aliran dua fasa (gas–cair, cair–padat) pengantar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliran dua fasa (gas–cair tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aliran dua fasa (gas–cair dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliran dua fasa (gas–cair, cair–padat) pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (aliran dua fasa (gas–cair; cair–padat) pengantar) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliran dua fasa (gas–cair, cair–padat) pengantar bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliran dua fasa (gas–cair, cair–padat) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar diambil kasus yang memuat aliran dua fasa (gas–cair, lalu aliran dua fasa (gas–cair, cair–padat) pengantar dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliran dua fasa (gas–cair dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliran dua fasa (gas–cair, cair–padat) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aliran dua fasa (gas–cair, cair–padat) pengantar, kekeliruan khas pembaca adalah tertukar antara aliran dua fasa (gas–cair dan cair–padat) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliran dua fasa (gas–cair tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok kegagalan model aliran dua fasa (gas–cair pada subbab ini</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — aliran dua fasa (gas–cair; cair–padat) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aliran dua fasa (gas–cair, cair–padat) pengantar pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aliran dua fasa (gas–cair, cair–padat) pengantar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliran dua fasa (gas–cair dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aliran dua fasa (gas–cair dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — aliran dua fasa (gas–cair; cair–padat) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Bernoulli ditambah head loss untuk fluida nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aliran dua fasa (gas–cair, cair–padat) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kavitasi: gelembung uap runtuh mengikis permukaan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliran dua fasa (gas–cair — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliran dua fasa (gas–cair, cair–padat) pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — aliran dua fasa (gas–cair; cair–padat) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliran dua fasa (gas–cair, cair–padat) pengantar bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliran dua fasa (gas–cair, cair–padat) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar diambil kasus yang memuat aliran dua fasa (gas–cair, lalu aliran dua fasa (gas–cair, cair–padat) pengantar dikerjakan mengikuti pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliran dua fasa (gas–cair dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliran dua fasa (gas–cair, cair–padat) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar") dan subbab berikutnya ("Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aliran dua fasa (gas–cair, cair–padat) pengantar, kekeliruan khas pembaca adalah tertukar antara aliran dua fasa (gas–cair dan cair–padat) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliran dua fasa (gas–cair tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aliran dua fasa (gas–cair dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliran dua fasa (gas–cair, cair–padat) pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — aliran dua fasa (gas–cair; cair–padat) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliran dua fasa (gas–cair, cair–padat) pengantar bertumpu pada pakem kelompok ini: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliran dua fasa (gas–cair, cair–padat) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar diambil kasus yang memuat aliran dua fasa (gas–cair, lalu aliran dua fasa (gas–cair, cair–padat) pengantar dikerjakan mengikuti pakem Bernoulli ditambah head loss untuk fluida nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliran dua fasa (gas–cair dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliran dua fasa (gas–cair, cair–padat) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar untuk dipakai pada bab berikutnya, "Fluidisasi". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk aliran dua fasa (gas–cair, cair–padat) pengantar dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Fluidisasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian fluidisasi dan kedudukannya dalam bab ini; Penerapan fluidisasi pada kasus nyata; Batas keabsahan dan kegagalan model fluidisasi; Salah tafsir yang lazim mengenai fluidisasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fluidisasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fluidisasi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian fluidisasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluidisasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fluidisasi dalam fluidisasi</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluidisasi dipahami mengikuti pakem kelompok Mekanika Fluida — lapisan batas memisah di gradien tekanan melawan. Pembaca dikenalkan pada kosakata pokoknya — fluidisasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fluidisasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluidisasi bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluidisasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fluidisasi diambil kasus yang memuat fluidisasi, lalu fluidisasi dikerjakan mengikuti pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluidisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluidisasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fluidisasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan fluidisasi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluidisasi meletakkan bekal bagi seluruh rangkaian fluidisasi. Ke depan, hasilnya diteruskan ke "Penerapan fluidisasi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan fluidisasi dengan pakem kavitasi: gelembung uap runtuh mengikis permukaan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan fluidisasi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian fluidisasi. Pada akhir subbab, pembaca sanggup membedakan fluidisasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam fluidisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fluidisasi pada kasus nyata dalam fluidisasi</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; kerangka kerja terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluidisasi dipahami mengikuti pakem kelompok Mekanika Fluida — lapisan batas memisah di gradien tekanan melawan. Istilah penyusunnya — fluidisasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fluidisasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluidisasi bertumpu pada pakem kelompok ini: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluidisasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fluidisasi diambil kasus yang memuat fluidisasi, lalu fluidisasi dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluidisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluidisasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fluidisasi. Ruang subbab sebelumnya ("Pengertian fluidisasi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fluidisasi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan fluidisasi dengan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fluidisasi, kekeliruan khas pembaca adalah tertukar antara fluidisasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian fluidisasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluidisasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam fluidisasi</li>
    <li>Pokok kegagalan model fluidisasi pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluidisasi, dibaca persis dalam pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — fluidisasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fluidisasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluidisasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluidisasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fluidisasi yang memuat fluidisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli ditambah head loss untuk fluida nyata diterapkan pada fluidisasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluidisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluidisasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fluidisasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fluidisasi pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fluidisasi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian fluidisasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluidisasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fluidisasi dalam fluidisasi</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluidisasi, dibaca persis dalam pakem kelompok Mekanika Fluida: kavitasi: gelembung uap runtuh mengikis permukaan. Pembaca dikenalkan pada kosakata pokoknya — fluidisasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fluidisasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluidisasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluidisasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fluidisasi yang memuat fluidisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli ditambah head loss untuk fluida nyata diterapkan pada fluidisasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluidisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluidisasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fluidisasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fluidisasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fluidisasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fluidisasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diagram Moody mengaitkan faktor gesek dan kekasaran pipa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fluidisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluidisasi secara tepat dalam rangkaian fluidisasi. Pada akhir subbab, pembaca sanggup membedakan fluidisasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam fluidisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fluidisasi dalam fluidisasi</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluidisasi sebagaimana dirumuskan pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Istilah penyusunnya — fluidisasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fluidisasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluidisasi diringkas oleh pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluidisasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluidisasi dari awal sampai akhir: rumusan soal, penerapan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak pada fluidisasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluidisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluidisasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fluidisasi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fluidisasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai fluidisasi" sebagai bekal masuk; tanpa bekal itu, fluidisasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fluidisasi untuk dipakai pada bab berikutnya, "Mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kavitasi: gelembung uap runtuh mengikis permukaan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluidisasi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian aliran dua fasa (gas–cair, cair–padat) pengantar dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar; Pertanyaan terbuka terkait aliran dua fasa (gas–cair, cair–padat) pengantar; Sejarah singkat pemahaman tentang aliran dua fasa (gas–cair, cair–padat) pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aliran dua fasa (gas–cair, cair–padat) pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliran dua fasa (gas–cair — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aliran dua fasa (gas–cair dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — aliran dua fasa (gas–cair; cair–padat) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aliran dua fasa (gas–cair, cair–padat) pengantar meletakkan bekal bagi seluruh rangkaian mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliran dua fasa (gas–cair tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok kegagalan model aliran dua fasa (gas–cair pada subbab ini</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliran dua fasa (gas–cair, cair–padat) pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — aliran dua fasa (gas–cair; cair–padat) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliran dua fasa (gas–cair, cair–padat) pengantar diringkas oleh pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliran dua fasa (gas–cair, cair–padat) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliran dua fasa (gas–cair dari awal sampai akhir: rumusan soal, penerapan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 pada aliran dua fasa (gas–cair, cair–padat) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliran dua fasa (gas–cair yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliran dua fasa (gas–cair, cair–padat) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Pengertian aliran dua fasa (gas–cair, cair–padat) pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aliran dua fasa (gas–cair, cair–padat) pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliran dua fasa (gas–cair, cair–padat) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliran dua fasa (gas–cair — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aliran dua fasa (gas–cair dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliran dua fasa (gas–cair, cair–padat) pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (aliran dua fasa (gas–cair; cair–padat) pengantar) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliran dua fasa (gas–cair, cair–padat) pengantar bertumpu pada pakem kelompok ini: lapisan batas memisah di gradien tekanan melawan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliran dua fasa (gas–cair, cair–padat) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar diambil kasus yang memuat aliran dua fasa (gas–cair, lalu aliran dua fasa (gas–cair, cair–padat) pengantar dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliran dua fasa (gas–cair dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliran dua fasa (gas–cair, cair–padat) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar dengan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliran dua fasa (gas–cair — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aliran dua fasa (gas–cair dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliran dua fasa (gas–cair, cair–padat) pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — aliran dua fasa (gas–cair; cair–padat) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliran dua fasa (gas–cair, cair–padat) pengantar diringkas oleh pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliran dua fasa (gas–cair, cair–padat) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliran dua fasa (gas–cair dari awal sampai akhir: rumusan soal, penerapan pakem lapisan batas memisah di gradien tekanan melawan pada aliran dua fasa (gas–cair, cair–padat) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliran dua fasa (gas–cair yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliran dua fasa (gas–cair, cair–padat) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aliran dua fasa (gas–cair, cair–padat) pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliran dua fasa (gas–cair, cair–padat) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliran dua fasa (gas–cair — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (aliran dua fasa (gas–cair; cair–padat) pengantar) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli ditambah head loss untuk fluida nyata diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aliran dua fasa (gas–cair, cair–padat) pengantar") dan subbab berikutnya ("Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliran dua fasa (gas–cair tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aliran dua fasa (gas–cair dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (aliran dua fasa (gas–cair; cair–padat) pengantar) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli ditambah head loss untuk fluida nyata diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aliran dua fasa (gas–cair, cair–padat) pengantar untuk dipakai pada bab berikutnya, "Metode beda hingga untuk konduksi dan analisis stabilitasnya". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Metode beda hingga untuk konduksi dan analisis stabilitasnya</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian metode beda hingga untuk konduksi dan analisis stabilitasnya dan kedudukannya dalam bab ini; Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah; Penerapan metode beda hingga untuk konduksi dan analisis stabilitasnya pada kasus nyata; Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metode beda hingga untuk konduksi dan analisis stabilitasnya dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian metode beda hingga untuk konduksi dan analisis stabilitasnya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode beda hingga untuk konduksi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metode beda hingga untuk konduksi dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kavitasi: gelembung uap runtuh mengikis permukaan. Unsur istilah yang menyusunnya (metode beda hingga untuk konduksi; analisis stabilitasnya) diurai lebih dulu, sebab kekeliruan pada metode beda hingga untuk konduksi dan analisis stabilitasnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem lapisan batas memisah di gradien tekanan melawan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode beda hingga untuk konduksi dan analisis stabilitasnya meletakkan bekal bagi seluruh rangkaian metode beda hingga untuk konduksi dan analisis stabilitasnya. Ke depan, hasilnya diteruskan ke "Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode beda hingga untuk konduksi dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya langkah demi langkah pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: lapisan batas memisah di gradien tekanan melawan. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metode beda hingga untuk konduksi dan analisis stabilitasnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli ditambah head loss untuk fluida nyata pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian metode beda hingga untuk konduksi dan analisis stabilitasnya dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan metode beda hingga untuk konduksi dan analisis stabilitasnya pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metode beda hingga untuk konduksi dan analisis stabilitasnya dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan metode beda hingga untuk konduksi dan analisis stabilitasnya pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode beda hingga untuk konduksi dan analisis stabilitasnya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam metode beda hingga untuk konduksi dan analisis stabilitasnya. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan metode beda hingga untuk konduksi dan analisis stabilitasnya pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan metode beda hingga untuk konduksi dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metode beda hingga untuk konduksi dan analisis stabilitasnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metode beda hingga untuk konduksi dan analisis stabilitasnya yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metode beda hingga untuk konduksi dan analisis stabilitasnya. Ruang subbab sebelumnya ("Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kavitasi: gelembung uap runtuh mengikis permukaan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode beda hingga untuk konduksi dan analisis stabilitasnya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Darcy-Weisbach: rugi mayor gesekan, minor dari fitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metode beda hingga untuk konduksi dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode beda hingga untuk konduksi dan analisis stabilitasnya dipahami mengikuti pakem kelompok Mekanika Fluida — Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metode beda hingga untuk konduksi dan analisis stabilitasnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode beda hingga untuk konduksi dan analisis stabilitasnya bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode beda hingga untuk konduksi dan analisis stabilitasnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metode beda hingga untuk konduksi dan analisis stabilitasnya diambil kasus yang memuat metode beda hingga untuk konduksi, lalu metode beda hingga untuk konduksi dan analisis stabilitasnya dikerjakan mengikuti pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode beda hingga untuk konduksi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode beda hingga untuk konduksi dan analisis stabilitasnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metode beda hingga untuk konduksi dan analisis stabilitasnya. Ruang subbab sebelumnya ("Penerapan metode beda hingga untuk konduksi dan analisis stabilitasnya pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan metode beda hingga untuk konduksi dan analisis stabilitasnya pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian metode beda hingga untuk konduksi dan analisis stabilitasnya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode beda hingga untuk konduksi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Unsur istilah yang menyusunnya (metode beda hingga untuk konduksi; analisis stabilitasnya) diurai lebih dulu, sebab kekeliruan pada metode beda hingga untuk konduksi dan analisis stabilitasnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metode beda hingga untuk konduksi dan analisis stabilitasnya yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kavitasi: gelembung uap runtuh mengikis permukaan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian metode beda hingga untuk konduksi dan analisis stabilitasnya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode beda hingga untuk konduksi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode beda hingga untuk konduksi dan analisis stabilitasnya dipahami mengikuti pakem kelompok Mekanika Fluida — bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metode beda hingga untuk konduksi dan analisis stabilitasnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode beda hingga untuk konduksi dan analisis stabilitasnya bertumpu pada pakem kelompok ini: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode beda hingga untuk konduksi dan analisis stabilitasnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metode beda hingga untuk konduksi dan analisis stabilitasnya diambil kasus yang memuat metode beda hingga untuk konduksi, lalu metode beda hingga untuk konduksi dan analisis stabilitasnya dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode beda hingga untuk konduksi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode beda hingga untuk konduksi dan analisis stabilitasnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal metode beda hingga untuk konduksi dan analisis stabilitasnya untuk dipakai pada bab berikutnya, "Pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan metode beda hingga untuk konduksi dan analisis stabilitasnya dengan pakem Bernoulli ditambah head loss untuk fluida nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode beda hingga untuk konduksi dan analisis stabilitasnya, kekeliruan khas pembaca adalah tertukar antara metode beda hingga untuk konduksi dan analisis stabilitasnya, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata; Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh; Salah tafsir yang lazim mengenai computational fluid dynamics (CFD) — diskritisasi, mesh; Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok computational fluid dynamics (CFD) — diskritisasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan computational fluid dynamics (CFD) — diskritisasi dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok mesh pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah computational fluid dynamics (CFD) — diskritisasi, mesh, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — computational fluid dynamics (CFD) — diskritisasi; mesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks computational fluid dynamics (CFD) — diskritisasi, mesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada computational fluid dynamics (CFD) — diskritisasi, mesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh yang memuat computational fluid dynamics (CFD) — diskritisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada computational fluid dynamics (CFD) — diskritisasi, mesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada computational fluid dynamics (CFD) — diskritisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada computational fluid dynamics (CFD) — diskritisasi, mesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, computational fluid dynamics (CFD) — diskritisasi, mesh meletakkan bekal bagi seluruh rangkaian pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada computational fluid dynamics (CFD) — diskritisasi, mesh ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diagram Moody mengaitkan faktor gesek dan kekasaran pipa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil computational fluid dynamics (CFD) — diskritisasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok kegagalan model computational fluid dynamics (CFD) — diskritisasi pada subbab ini</li>
    <li>Pokok mesh pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti computational fluid dynamics (CFD) — diskritisasi, mesh sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — computational fluid dynamics (CFD) — diskritisasi; mesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur computational fluid dynamics (CFD) — diskritisasi, mesh diringkas oleh pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi computational fluid dynamics (CFD) — diskritisasi, mesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus computational fluid dynamics (CFD) — diskritisasi dari awal sampai akhir: rumusan soal, penerapan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa pada computational fluid dynamics (CFD) — diskritisasi, mesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data computational fluid dynamics (CFD) — diskritisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang computational fluid dynamics (CFD) — diskritisasi, mesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab sebelumnya ("Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai computational fluid dynamics (CFD) — diskritisasi, mesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil computational fluid dynamics (CFD) — diskritisasi, mesh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Pada akhir subbab, pembaca sanggup membedakan computational fluid dynamics (CFD) — diskritisasi dari mesh dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai computational fluid dynamics (CFD) — diskritisasi dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok mesh pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah computational fluid dynamics (CFD) — diskritisasi, mesh, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — computational fluid dynamics (CFD) — diskritisasi; mesh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks computational fluid dynamics (CFD) — diskritisasi, mesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada computational fluid dynamics (CFD) — diskritisasi, mesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh yang memuat computational fluid dynamics (CFD) — diskritisasi: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada computational fluid dynamics (CFD) — diskritisasi, mesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada computational fluid dynamics (CFD) — diskritisasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada computational fluid dynamics (CFD) — diskritisasi, mesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh") dan subbab berikutnya ("Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada computational fluid dynamics (CFD) — diskritisasi, mesh ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diagram Moody mengaitkan faktor gesek dan kekasaran pipa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai computational fluid dynamics (CFD) — diskritisasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok mesh pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti computational fluid dynamics (CFD) — diskritisasi, mesh sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Istilah penyusunnya — computational fluid dynamics (CFD) — diskritisasi; mesh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur computational fluid dynamics (CFD) — diskritisasi, mesh diringkas oleh pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi computational fluid dynamics (CFD) — diskritisasi, mesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus computational fluid dynamics (CFD) — diskritisasi dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli ditambah head loss untuk fluida nyata pada computational fluid dynamics (CFD) — diskritisasi, mesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data computational fluid dynamics (CFD) — diskritisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang computational fluid dynamics (CFD) — diskritisasi, mesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai computational fluid dynamics (CFD) — diskritisasi, mesh") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai computational fluid dynamics (CFD) — diskritisasi, mesh" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan computational fluid dynamics (CFD) — diskritisasi, mesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil computational fluid dynamics (CFD) — diskritisasi, mesh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan computational fluid dynamics (CFD) — diskritisasi, mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil computational fluid dynamics (CFD) — diskritisasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan computational fluid dynamics (CFD) — diskritisasi dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok mesh pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti computational fluid dynamics (CFD) — diskritisasi, mesh sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Unsur istilah yang menyusunnya (computational fluid dynamics (CFD) — diskritisasi; mesh) diurai lebih dulu, sebab kekeliruan pada pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur computational fluid dynamics (CFD) — diskritisasi, mesh diringkas oleh pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi computational fluid dynamics (CFD) — diskritisasi, mesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus computational fluid dynamics (CFD) — diskritisasi dari awal sampai akhir: rumusan soal, penerapan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa pada computational fluid dynamics (CFD) — diskritisasi, mesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data computational fluid dynamics (CFD) — diskritisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang computational fluid dynamics (CFD) — diskritisasi, mesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada pencampuran pengantar". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil computational fluid dynamics (CFD) — diskritisasi, mesh sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada computational fluid dynamics (CFD) — diskritisasi, mesh rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: computational fluid dynamics (CFD) — diskritisasi, mesh. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Besaran dan hubungan kunci pada pencampuran pengantar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui mekanisme pencampuran pengantar langkah demi langkah; Bukti, data, dan contoh pendukung pencampuran pengantar; Salah tafsir yang lazim mengenai pencampuran pengantar; Pertanyaan terbuka terkait pencampuran pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada pencampuran pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme pencampuran pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian besaran dan hubungan kunci pada pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pencampuran pengantar langkah demi langkah dalam besaran dan hubungan kunci pada pencampuran pengantar</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — lapisan batas memisah di gradien tekanan melawan. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada pencampuran pengantar. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pencampuran pengantar meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada pencampuran pengantar. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada pencampuran pengantar dengan pakem kavitasi: gelembung uap runtuh mengikis permukaan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pencampuran pengantar, kekeliruan khas pembaca adalah tertukar antara pencampuran pengantar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian besaran dan hubungan kunci pada pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada pencampuran pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada pencampuran pengantar. Ruang subbab sebelumnya ("Mekanisme pencampuran pengantar langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pencampuran pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada pencampuran pengantar dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian besaran dan hubungan kunci pada pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pencampuran pengantar dalam besaran dan hubungan kunci pada pencampuran pengantar</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem lapisan batas memisah di gradien tekanan melawan pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pencampuran pengantar") dan subbab berikutnya ("Pertanyaan terbuka terkait pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pencampuran pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada pencampuran pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bernoulli ditambah head loss untuk fluida nyata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian besaran dan hubungan kunci pada pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pencampuran pengantar dalam besaran dan hubungan kunci pada pencampuran pengantar</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada pencampuran pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pencampuran pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada pencampuran pengantar dengan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian besaran dan hubungan kunci pada pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pencampuran pengantar dalam besaran dan hubungan kunci pada pencampuran pengantar</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada pencampuran pengantar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pencampuran pengantar") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian besaran dan hubungan kunci pada pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pencampuran pengantar dalam besaran dan hubungan kunci pada pencampuran pengantar</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") dan subbab berikutnya ("Sintesis sementara mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pencampuran pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada pencampuran pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian besaran dan hubungan kunci pada pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pencampuran pengantar dalam besaran dan hubungan kunci pada pencampuran pengantar</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kavitasi: gelembung uap runtuh mengikis permukaan diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada pencampuran pengantar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada pencampuran pengantar untuk dipakai pada bab berikutnya, "Pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui besaran penentu dan hubungan dasar metode beda hingga untuk konduksi dan analisis stabilitasnya; Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah; Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya; Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok hubungan dasar metode beda hingga untuk konduksi pada subbab ini</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Ruang subbab berikutnya ("Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode beda hingga untuk konduksi dan analisis stabilitasnya meletakkan bekal bagi seluruh rangkaian pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Ke depan, hasilnya diteruskan ke "Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode beda hingga untuk konduksi dan analisis stabilitasnya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (lapisan batas memisah di gradien tekanan melawan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode beda hingga untuk konduksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode beda hingga untuk konduksi dalam pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (metode beda hingga untuk konduksi; analisis stabilitasnya) diurai lebih dulu, sebab kekeliruan pada pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Bernoulli ditambah head loss untuk fluida nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode beda hingga untuk konduksi dan analisis stabilitasnya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metode beda hingga untuk konduksi pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Unsur istilah yang menyusunnya (metode beda hingga untuk konduksi; analisis stabilitasnya) diurai lebih dulu, sebab kekeliruan pada pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli ditambah head loss untuk fluida nyata diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dalam pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Unsur istilah yang menyusunnya (metode beda hingga untuk konduksi; analisis stabilitasnya) diurai lebih dulu, sebab kekeliruan pada pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli ditambah head loss untuk fluida nyata pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metode beda hingga untuk konduksi dalam pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode beda hingga untuk konduksi dan analisis stabilitasnya dipahami mengikuti pakem kelompok Mekanika Fluida — diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Unsur istilah yang menyusunnya (metode beda hingga untuk konduksi; analisis stabilitasnya) diurai lebih dulu, sebab kekeliruan pada pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode beda hingga untuk konduksi dan analisis stabilitasnya bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode beda hingga untuk konduksi dan analisis stabilitasnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya diambil kasus yang memuat metode beda hingga untuk konduksi, lalu metode beda hingga untuk konduksi dan analisis stabilitasnya dikerjakan mengikuti pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode beda hingga untuk konduksi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode beda hingga untuk konduksi dan analisis stabilitasnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang pencampuran pengantar". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pendalaman: metode beda hingga untuk konduksi dan analisis stabilitasnya dengan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Sejarah perkembangan pemahaman tentang pencampuran pengantar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui mekanisme pencampuran pengantar langkah demi langkah; Salah tafsir yang lazim mengenai pencampuran pengantar; Pertanyaan terbuka terkait pencampuran pengantar; Sejarah singkat pemahaman tentang pencampuran pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang pencampuran pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme pencampuran pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pencampuran pengantar langkah demi langkah dalam sejarah perkembangan pemahaman tentang pencampuran pengantar</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pencampuran pengantar meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang pencampuran pengantar. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Bernoulli ditambah head loss untuk fluida nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pencampuran pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang pencampuran pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem lapisan batas memisah di gradien tekanan melawan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pencampuran pengantar dalam sejarah perkembangan pemahaman tentang pencampuran pengantar</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kavitasi: gelembung uap runtuh mengikis permukaan diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang pencampuran pengantar. Ruang subbab sebelumnya ("Mekanisme pencampuran pengantar langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pencampuran pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pencampuran pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Darcy-Weisbach: rugi mayor gesekan, minor dari fitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pencampuran pengantar dalam sejarah perkembangan pemahaman tentang pencampuran pengantar</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang pencampuran pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pencampuran pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pencampuran pengantar dalam sejarah perkembangan pemahaman tentang pencampuran pengantar</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang pencampuran pengantar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pencampuran pengantar") dan subbab berikutnya ("Sintesis sementara mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pencampuran pengantar dalam sejarah perkembangan pemahaman tentang pencampuran pengantar</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang pencampuran pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang pencampuran pengantar untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang pencampuran pengantar". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Batas keabsahan uraian tentang pencampuran pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui besaran penentu dan hubungan dasar pencampuran pengantar; Batas keabsahan dan kegagalan model pencampuran pengantar; Salah tafsir yang lazim mengenai pencampuran pengantar; Sejarah singkat pemahaman tentang pencampuran pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang pencampuran pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian batas keabsahan uraian tentang pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang pencampuran pengantar</li>
    <li>Pokok hubungan dasar pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: lapisan batas memisah di gradien tekanan melawan. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang pencampuran pengantar. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pencampuran pengantar meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang pencampuran pengantar. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Bernoulli ditambah head loss untuk fluida nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pencampuran pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kavitasi: gelembung uap runtuh mengikis permukaan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian batas keabsahan uraian tentang pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang pencampuran pengantar</li>
    <li>Pokok kegagalan model pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: lapisan batas memisah di gradien tekanan melawan. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang pencampuran pengantar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pencampuran pengantar") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian batas keabsahan uraian tentang pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pencampuran pengantar dalam batas keabsahan uraian tentang pencampuran pengantar</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; kerangka kerja terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: lapisan batas memisah di gradien tekanan melawan. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pencampuran pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pencampuran pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang pencampuran pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian batas keabsahan uraian tentang pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pencampuran pengantar dalam batas keabsahan uraian tentang pencampuran pengantar</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — lapisan batas memisah di gradien tekanan melawan. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang pencampuran pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pencampuran pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pencampuran pengantar dengan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian batas keabsahan uraian tentang pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pencampuran pengantar dalam batas keabsahan uraian tentang pencampuran pengantar</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: lapisan batas memisah di gradien tekanan melawan. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang pencampuran pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") dan subbab berikutnya ("Sintesis sementara mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Bernoulli ditambah head loss untuk fluida nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian batas keabsahan uraian tentang pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pencampuran pengantar dalam batas keabsahan uraian tentang pencampuran pengantar</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: lapisan batas memisah di gradien tekanan melawan. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang pencampuran pengantar untuk dipakai pada bab berikutnya, "Studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kavitasi: gelembung uap runtuh mengikis permukaan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui besaran penentu dan hubungan dasar metode beda hingga untuk konduksi dan analisis stabilitasnya; Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah; Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya; Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan metode beda hingga untuk konduksi dari analisis stabilitasnya dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata</li>
    <li>Pokok hubungan dasar metode beda hingga untuk konduksi pada subbab ini</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Ruang subbab berikutnya ("Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode beda hingga untuk konduksi dan analisis stabilitasnya meletakkan bekal bagi seluruh rangkaian studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada metode beda hingga untuk konduksi dan analisis stabilitasnya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode beda hingga untuk konduksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme metode beda hingga untuk konduksi dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata</li>
    <li>Pokok analisis stabilitasnya langkah demi langkah pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; kerangka kerja terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kavitasi: gelembung uap runtuh mengikis permukaan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode beda hingga untuk konduksi dan analisis stabilitasnya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metode beda hingga untuk konduksi pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode beda hingga untuk konduksi dan analisis stabilitasnya dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode beda hingga untuk konduksi dan analisis stabilitasnya bertumpu pada pakem kelompok ini: kavitasi: gelembung uap runtuh mengikis permukaan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode beda hingga untuk konduksi dan analisis stabilitasnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata diambil kasus yang memuat metode beda hingga untuk konduksi, lalu metode beda hingga untuk konduksi dan analisis stabilitasnya dikerjakan mengikuti pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode beda hingga untuk konduksi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode beda hingga untuk konduksi dan analisis stabilitasnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme metode beda hingga untuk konduksi dan analisis stabilitasnya langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata dengan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode beda hingga untuk konduksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata</li>
    <li>Pokok kegagalan model metode beda hingga untuk konduksi pada subbab ini</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode beda hingga untuk konduksi dan analisis stabilitasnya dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode beda hingga untuk konduksi dan analisis stabilitasnya bertumpu pada pakem kelompok ini: lapisan batas memisah di gradien tekanan melawan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode beda hingga untuk konduksi dan analisis stabilitasnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata diambil kasus yang memuat metode beda hingga untuk konduksi, lalu metode beda hingga untuk konduksi dan analisis stabilitasnya dikerjakan mengikuti pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode beda hingga untuk konduksi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode beda hingga untuk konduksi dan analisis stabilitasnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata dengan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode beda hingga untuk konduksi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem kavitasi: gelembung uap runtuh mengikis permukaan diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode beda hingga untuk konduksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metode beda hingga untuk konduksi dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: metode beda hingga untuk konduksi dan analisis stabilitasnya pada sistem nyata untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang pencampuran pengantar". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Salah tafsir yang lazim tentang pencampuran pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian pencampuran pengantar dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung pencampuran pengantar; Pertanyaan terbuka terkait pencampuran pengantar; Sejarah singkat pemahaman tentang pencampuran pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang pencampuran pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pencampuran pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pencampuran pengantar dalam salah tafsir yang lazim tentang pencampuran pengantar</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang pencampuran pengantar. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pencampuran pengantar meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang pencampuran pengantar. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang pencampuran pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pencampuran pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang pencampuran pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang pencampuran pengantar. Ruang subbab sebelumnya ("Pengertian pencampuran pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pencampuran pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pencampuran pengantar dalam salah tafsir yang lazim tentang pencampuran pengantar</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — lapisan batas memisah di gradien tekanan melawan. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang pencampuran pengantar. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pencampuran pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang pencampuran pengantar dengan pakem Bernoulli ditambah head loss untuk fluida nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pencampuran pengantar dalam salah tafsir yang lazim tentang pencampuran pengantar</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kavitasi: gelembung uap runtuh mengikis permukaan. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli ditambah head loss untuk fluida nyata pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang pencampuran pengantar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pencampuran pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang pencampuran pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pencampuran pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pencampuran pengantar dalam salah tafsir yang lazim tentang pencampuran pengantar</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang pencampuran pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang pencampuran pengantar untuk dipakai pada bab berikutnya, "Bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kavitasi: gelembung uap runtuh mengikis permukaan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian computational fluid dynamics (CFD) — diskritisasi, mesh dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung computational fluid dynamics (CFD) — diskritisasi, mesh; Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata; Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian computational fluid dynamics (CFD) — diskritisasi, mesh dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok computational fluid dynamics (CFD) — diskritisasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian computational fluid dynamics (CFD) — diskritisasi dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok mesh pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: computational fluid dynamics (CFD) — diskritisasi, mesh dipahami mengikuti pakem kelompok Mekanika Fluida — Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — computational fluid dynamics (CFD) — diskritisasi; mesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada computational fluid dynamics (CFD) — diskritisasi, mesh bertumpu pada pakem kelompok ini: kavitasi: gelembung uap runtuh mengikis permukaan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal computational fluid dynamics (CFD) — diskritisasi, mesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh diambil kasus yang memuat computational fluid dynamics (CFD) — diskritisasi, lalu computational fluid dynamics (CFD) — diskritisasi, mesh dikerjakan mengikuti pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data computational fluid dynamics (CFD) — diskritisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga computational fluid dynamics (CFD) — diskritisasi, mesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, computational fluid dynamics (CFD) — diskritisasi, mesh meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung computational fluid dynamics (CFD) — diskritisasi, mesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh dengan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung computational fluid dynamics (CFD) — diskritisasi, mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai computational fluid dynamics (CFD) — diskritisasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung computational fluid dynamics (CFD) — diskritisasi pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: computational fluid dynamics (CFD) — diskritisasi, mesh dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — computational fluid dynamics (CFD) — diskritisasi; mesh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada computational fluid dynamics (CFD) — diskritisasi, mesh bertumpu pada pakem kelompok ini: lapisan batas memisah di gradien tekanan melawan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal computational fluid dynamics (CFD) — diskritisasi, mesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh diambil kasus yang memuat computational fluid dynamics (CFD) — diskritisasi, lalu computational fluid dynamics (CFD) — diskritisasi, mesh dikerjakan mengikuti pakem Bernoulli ditambah head loss untuk fluida nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data computational fluid dynamics (CFD) — diskritisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga computational fluid dynamics (CFD) — diskritisasi, mesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab sebelumnya ("Pengertian computational fluid dynamics (CFD) — diskritisasi, mesh dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian computational fluid dynamics (CFD) — diskritisasi, mesh dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh dengan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Pada akhir subbab, pembaca sanggup membedakan computational fluid dynamics (CFD) — diskritisasi dari mesh dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan computational fluid dynamics (CFD) — diskritisasi dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok mesh pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: computational fluid dynamics (CFD) — diskritisasi, mesh dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — computational fluid dynamics (CFD) — diskritisasi; mesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada computational fluid dynamics (CFD) — diskritisasi, mesh bertumpu pada pakem kelompok ini: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal computational fluid dynamics (CFD) — diskritisasi, mesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh diambil kasus yang memuat computational fluid dynamics (CFD) — diskritisasi, lalu computational fluid dynamics (CFD) — diskritisasi, mesh dikerjakan mengikuti pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data computational fluid dynamics (CFD) — diskritisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga computational fluid dynamics (CFD) — diskritisasi, mesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung computational fluid dynamics (CFD) — diskritisasi, mesh") dan subbab berikutnya ("Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung computational fluid dynamics (CFD) — diskritisasi, mesh" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada computational fluid dynamics (CFD) — diskritisasi, mesh, kekeliruan khas pembaca adalah tertukar antara computational fluid dynamics (CFD) — diskritisasi dan mesh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Pada akhir subbab, pembaca sanggup membedakan computational fluid dynamics (CFD) — diskritisasi dari mesh dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok kegagalan model computational fluid dynamics (CFD) — diskritisasi pada subbab ini</li>
    <li>Pokok mesh pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti computational fluid dynamics (CFD) — diskritisasi, mesh sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — computational fluid dynamics (CFD) — diskritisasi; mesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur computational fluid dynamics (CFD) — diskritisasi, mesh diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi computational fluid dynamics (CFD) — diskritisasi, mesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus computational fluid dynamics (CFD) — diskritisasi dari awal sampai akhir: rumusan soal, penerapan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa pada computational fluid dynamics (CFD) — diskritisasi, mesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data computational fluid dynamics (CFD) — diskritisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang computational fluid dynamics (CFD) — diskritisasi, mesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan computational fluid dynamics (CFD) — diskritisasi, mesh pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil computational fluid dynamics (CFD) — diskritisasi, mesh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok computational fluid dynamics (CFD) — diskritisasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok mesh pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: computational fluid dynamics (CFD) — diskritisasi, mesh dipahami mengikuti pakem kelompok Mekanika Fluida — lapisan batas memisah di gradien tekanan melawan. Pembaca dikenalkan pada kosakata pokoknya — computational fluid dynamics (CFD) — diskritisasi; mesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada computational fluid dynamics (CFD) — diskritisasi, mesh bertumpu pada pakem kelompok ini: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal computational fluid dynamics (CFD) — diskritisasi, mesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh diambil kasus yang memuat computational fluid dynamics (CFD) — diskritisasi, lalu computational fluid dynamics (CFD) — diskritisasi, mesh dikerjakan mengikuti pakem Bernoulli ditambah head loss untuk fluida nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data computational fluid dynamics (CFD) — diskritisasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga computational fluid dynamics (CFD) — diskritisasi, mesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh") dan subbab berikutnya ("Sintesis sementara mengenai computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model computational fluid dynamics (CFD) — diskritisasi, mesh" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai computational fluid dynamics (CFD) — diskritisasi, mesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh dengan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan computational fluid dynamics (CFD) — diskritisasi, mesh secara tepat dalam rangkaian bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai computational fluid dynamics (CFD) — diskritisasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai computational fluid dynamics (CFD) — diskritisasi dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh</li>
    <li>Pokok mesh pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti computational fluid dynamics (CFD) — diskritisasi, mesh sebagaimana dirumuskan pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Unsur istilah yang menyusunnya (computational fluid dynamics (CFD) — diskritisasi; mesh) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur computational fluid dynamics (CFD) — diskritisasi, mesh diringkas oleh pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi computational fluid dynamics (CFD) — diskritisasi, mesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus computational fluid dynamics (CFD) — diskritisasi dari awal sampai akhir: rumusan soal, penerapan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak pada computational fluid dynamics (CFD) — diskritisasi, mesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data computational fluid dynamics (CFD) — diskritisasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang computational fluid dynamics (CFD) — diskritisasi, mesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait computational fluid dynamics (CFD) — diskritisasi, mesh" sebagai bekal masuk; tanpa bekal itu, computational fluid dynamics (CFD) — diskritisasi, mesh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai computational fluid dynamics (CFD) — diskritisasi, mesh untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil computational fluid dynamics (CFD) — diskritisasi, mesh sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah; Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar; Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar; Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliran dua fasa (gas–cair — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aliran dua fasa (gas–cair dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliran dua fasa (gas–cair, cair–padat) pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — aliran dua fasa (gas–cair; cair–padat) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliran dua fasa (gas–cair, cair–padat) pengantar bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliran dua fasa (gas–cair, cair–padat) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar diambil kasus yang memuat aliran dua fasa (gas–cair, lalu aliran dua fasa (gas–cair, cair–padat) pengantar dikerjakan mengikuti pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliran dua fasa (gas–cair dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliran dua fasa (gas–cair, cair–padat) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aliran dua fasa (gas–cair, cair–padat) pengantar meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar dengan pakem kavitasi: gelembung uap runtuh mengikis permukaan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aliran dua fasa (gas–cair, cair–padat) pengantar, kekeliruan khas pembaca adalah tertukar antara aliran dua fasa (gas–cair dan cair–padat) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliran dua fasa (gas–cair dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aliran dua fasa (gas–cair dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — aliran dua fasa (gas–cair; cair–padat) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli ditambah head loss untuk fluida nyata diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aliran dua fasa (gas–cair, cair–padat) pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aliran dua fasa (gas–cair, cair–padat) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Darcy-Weisbach: rugi mayor gesekan, minor dari fitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliran dua fasa (gas–cair — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliran dua fasa (gas–cair, cair–padat) pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — aliran dua fasa (gas–cair; cair–padat) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliran dua fasa (gas–cair, cair–padat) pengantar bertumpu pada pakem kelompok ini: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliran dua fasa (gas–cair, cair–padat) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar diambil kasus yang memuat aliran dua fasa (gas–cair, lalu aliran dua fasa (gas–cair, cair–padat) pengantar dikerjakan mengikuti pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliran dua fasa (gas–cair dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliran dua fasa (gas–cair, cair–padat) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aliran dua fasa (gas–cair, cair–padat) pengantar, kekeliruan khas pembaca adalah tertukar antara aliran dua fasa (gas–cair dan cair–padat) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Pada akhir subbab, pembaca sanggup membedakan aliran dua fasa (gas–cair dari cair–padat) pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliran dua fasa (gas–cair, cair–padat) pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Pembaca dikenalkan pada kosakata pokoknya — aliran dua fasa (gas–cair; cair–padat) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliran dua fasa (gas–cair, cair–padat) pengantar bertumpu pada pakem kelompok ini: kavitasi: gelembung uap runtuh mengikis permukaan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliran dua fasa (gas–cair, cair–padat) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar diambil kasus yang memuat aliran dua fasa (gas–cair, lalu aliran dua fasa (gas–cair, cair–padat) pengantar dikerjakan mengikuti pakem Bernoulli ditambah head loss untuk fluida nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliran dua fasa (gas–cair dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliran dua fasa (gas–cair, cair–padat) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar") dan subbab berikutnya ("Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar dengan pakem lapisan batas memisah di gradien tekanan melawan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aliran dua fasa (gas–cair, cair–padat) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliran dua fasa (gas–cair, cair–padat) pengantar secara tepat dalam rangkaian contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliran dua fasa (gas–cair dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aliran dua fasa (gas–cair dalam contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar</li>
    <li>Pokok cair–padat) pengantar pada subbab ini</li>
    <li>Kerangka: lapisan batas memisah di gradien tekanan melawan; dimensi hitung terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliran dua fasa (gas–cair, cair–padat) pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (aliran dua fasa (gas–cair; cair–padat) pengantar) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliran dua fasa (gas–cair, cair–padat) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar yang memuat aliran dua fasa (gas–cair: diketahui dan ditanyakan ditulis lebih dulu, pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa diterapkan pada aliran dua fasa (gas–cair, cair–padat) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliran dua fasa (gas–cair diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliran dua fasa (gas–cair, cair–padat) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aliran dua fasa (gas–cair, cair–padat) pengantar" sebagai bekal masuk; tanpa bekal itu, aliran dua fasa (gas–cair, cair–padat) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aliran dua fasa (gas–cair, cair–padat) pengantar untuk dipakai pada bab berikutnya, "Mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian metode beda hingga untuk konduksi dan analisis stabilitasnya dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya; Salah tafsir yang lazim mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya; Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian metode beda hingga untuk konduksi dan analisis stabilitasnya dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode beda hingga untuk konduksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian metode beda hingga untuk konduksi dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode beda hingga untuk konduksi dan analisis stabilitasnya meletakkan bekal bagi seluruh rangkaian mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung metode beda hingga untuk konduksi pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah metode beda hingga untuk konduksi dan analisis stabilitasnya, dibaca persis dalam pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya yang memuat metode beda hingga untuk konduksi: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada metode beda hingga untuk konduksi dan analisis stabilitasnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada metode beda hingga untuk konduksi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada metode beda hingga untuk konduksi dan analisis stabilitasnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian metode beda hingga untuk konduksi dan analisis stabilitasnya dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian metode beda hingga untuk konduksi dan analisis stabilitasnya dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode beda hingga untuk konduksi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai metode beda hingga untuk konduksi dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; kerangka kerja terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode beda hingga untuk konduksi dan analisis stabilitasnya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode beda hingga untuk konduksi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait metode beda hingga untuk konduksi dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode beda hingga untuk konduksi dan analisis stabilitasnya dipahami mengikuti pakem kelompok Mekanika Fluida — diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode beda hingga untuk konduksi dan analisis stabilitasnya bertumpu pada pakem kelompok ini: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode beda hingga untuk konduksi dan analisis stabilitasnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya diambil kasus yang memuat metode beda hingga untuk konduksi, lalu metode beda hingga untuk konduksi dan analisis stabilitasnya dikerjakan mengikuti pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode beda hingga untuk konduksi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode beda hingga untuk konduksi dan analisis stabilitasnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya dengan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode beda hingga untuk konduksi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode beda hingga untuk konduksi dan analisis stabilitasnya dipahami mengikuti pakem kelompok Mekanika Fluida — Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — metode beda hingga untuk konduksi; analisis stabilitasnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode beda hingga untuk konduksi dan analisis stabilitasnya bertumpu pada pakem kelompok ini: lapisan batas memisah di gradien tekanan melawan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode beda hingga untuk konduksi dan analisis stabilitasnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya diambil kasus yang memuat metode beda hingga untuk konduksi, lalu metode beda hingga untuk konduksi dan analisis stabilitasnya dikerjakan mengikuti pakem kavitasi: gelembung uap runtuh mengikis permukaan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode beda hingga untuk konduksi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode beda hingga untuk konduksi dan analisis stabilitasnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya") dan subbab berikutnya ("Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya dengan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode beda hingga untuk konduksi dan analisis stabilitasnya, kekeliruan khas pembaca adalah tertukar antara metode beda hingga untuk konduksi dan analisis stabilitasnya, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai metode beda hingga untuk konduksi dan analisis stabilitasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode beda hingga untuk konduksi dan analisis stabilitasnya secara tepat dalam rangkaian mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Pada akhir subbab, pembaca sanggup membedakan metode beda hingga untuk konduksi dari analisis stabilitasnya dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai metode beda hingga untuk konduksi dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya</li>
    <li>Pokok analisis stabilitasnya pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode beda hingga untuk konduksi dan analisis stabilitasnya sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Istilah penyusunnya — metode beda hingga untuk konduksi; analisis stabilitasnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode beda hingga untuk konduksi dan analisis stabilitasnya diringkas oleh pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode beda hingga untuk konduksi dan analisis stabilitasnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode beda hingga untuk konduksi dari awal sampai akhir: rumusan soal, penerapan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 pada metode beda hingga untuk konduksi dan analisis stabilitasnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode beda hingga untuk konduksi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode beda hingga untuk konduksi dan analisis stabilitasnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dan analisis stabilitasnya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan metode beda hingga untuk konduksi dan analisis stabilitasnya" sebagai bekal masuk; tanpa bekal itu, metode beda hingga untuk konduksi dan analisis stabilitasnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik metode beda hingga untuk konduksi dan analisis stabilitasnya untuk dipakai pada bab berikutnya, "Model teoretis untuk pencampuran pengantar". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode beda hingga untuk konduksi dan analisis stabilitasnya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Model teoretis untuk pencampuran pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian pencampuran pengantar dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pencampuran pengantar; Bukti, data, dan contoh pendukung pencampuran pengantar; Sejarah singkat pemahaman tentang pencampuran pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk pencampuran pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pencampuran pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian model teoretis untuk pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pencampuran pengantar dalam model teoretis untuk pencampuran pengantar</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; kerangka kerja terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: kavitasi: gelembung uap runtuh mengikis permukaan. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pencampuran pengantar meletakkan bekal bagi seluruh rangkaian model teoretis untuk pencampuran pengantar. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian model teoretis untuk pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk pencampuran pengantar</li>
    <li>Pokok hubungan dasar pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; dimensi hitung terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: lapisan batas memisah di gradien tekanan melawan. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pencampuran pengantar. Ruang subbab sebelumnya ("Pengertian pencampuran pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pencampuran pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pencampuran pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk pencampuran pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian model teoretis untuk pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk pencampuran pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; dimensi hitung terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pencampuran pengantar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pencampuran pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Bernoulli ditambah head loss untuk fluida nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian model teoretis untuk pencampuran pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pencampuran pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pencampuran pengantar dalam model teoretis untuk pencampuran pengantar</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk pencampuran pengantar. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pencampuran pengantar") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kavitasi: gelembung uap runtuh mengikis permukaan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian model teoretis untuk pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pencampuran pengantar dalam model teoretis untuk pencampuran pengantar</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pencampuran pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Bernoulli ditambah head loss untuk fluida nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pencampuran pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diagram Moody mengaitkan faktor gesek dan kekasaran pipa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian model teoretis untuk pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pencampuran pengantar dalam model teoretis untuk pencampuran pengantar</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: kavitasi: gelembung uap runtuh mengikis permukaan. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk pencampuran pengantar untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami pencampuran pengantar". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem lapisan batas memisah di gradien tekanan melawan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Perbandingan pendekatan dalam memahami pencampuran pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui pengertian pencampuran pengantar dan kedudukannya dalam bab ini; Penerapan pencampuran pengantar pada kasus nyata; Batas keabsahan dan kegagalan model pencampuran pengantar; Salah tafsir yang lazim mengenai pencampuran pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami pencampuran pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pencampuran pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pencampuran pengantar dalam perbandingan pendekatan dalam memahami pencampuran pengantar</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: Bernoulli ditambah head loss untuk fluida nyata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pencampuran pengantar dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pencampuran pengantar bertumpu pada pakem kelompok ini: lapisan batas memisah di gradien tekanan melawan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pencampuran pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami pencampuran pengantar diambil kasus yang memuat pencampuran pengantar, lalu pencampuran pengantar dikerjakan mengikuti pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pencampuran pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pencampuran pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Ruang subbab berikutnya ("Penerapan pencampuran pengantar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pencampuran pengantar meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami pencampuran pengantar. Ke depan, hasilnya diteruskan ke "Penerapan pencampuran pengantar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami pencampuran pengantar dengan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan pencampuran pengantar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pencampuran pengantar pada kasus nyata dalam perbandingan pendekatan dalam memahami pencampuran pengantar</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: lapisan batas memisah di gradien tekanan melawan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pencampuran pengantar, dibaca persis dalam pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pencampuran pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pencampuran pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami pencampuran pengantar yang memuat pencampuran pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada pencampuran pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pencampuran pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pencampuran pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Ruang subbab sebelumnya ("Pengertian pencampuran pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pencampuran pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pencampuran pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pencampuran pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pencampuran pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami pencampuran pengantar</li>
    <li>Pokok kegagalan model pencampuran pengantar pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Ruang subbab sebelumnya ("Penerapan pencampuran pengantar pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pencampuran pengantar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kavitasi: gelembung uap runtuh mengikis permukaan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pencampuran pengantar dalam perbandingan pendekatan dalam memahami pencampuran pengantar</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Unsur istilah yang menyusunnya (pencampuran pengantar) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami pencampuran pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pencampuran pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pencampuran pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pencampuran pengantar dalam perbandingan pendekatan dalam memahami pencampuran pengantar</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; dimensi hitung terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli ditambah head loss untuk fluida nyata pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami pencampuran pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pencampuran pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem lapisan batas memisah di gradien tekanan melawan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pencampuran pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pencampuran pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pencampuran pengantar dalam perbandingan pendekatan dalam memahami pencampuran pengantar</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; dimensi hitung terkait: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting. Pembaca dikenalkan pada kosakata pokoknya — pencampuran pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami pencampuran pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: lapisan batas memisah di gradien tekanan melawan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kavitasi: gelembung uap runtuh mengikis permukaan pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pencampuran pengantar") dan subbab berikutnya ("Sintesis sementara mengenai pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pencampuran pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pencampuran pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pencampuran pengantar secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pencampuran pengantar. Pada akhir subbab, pembaca sanggup membedakan pencampuran pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami pencampuran pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pencampuran pengantar dalam perbandingan pendekatan dalam memahami pencampuran pengantar</li>
    <li>Kerangka: Bernoulli ditambah head loss untuk fluida nyata; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pencampuran pengantar sebagaimana dirumuskan pakem kelompok Mekanika Fluida: diagram Moody mengaitkan faktor gesek dan kekasaran pipa. Istilah penyusunnya — pencampuran pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pencampuran pengantar diringkas oleh pakem kelompok berikut: kavitasi: gelembung uap runtuh mengikis permukaan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pencampuran pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pencampuran pengantar dari awal sampai akhir: rumusan soal, penerapan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 pada pencampuran pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pencampuran pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pencampuran pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami pencampuran pengantar. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pencampuran pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pencampuran pengantar" sebagai bekal masuk; tanpa bekal itu, pencampuran pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami pencampuran pengantar untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pencampuran pengantar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Mekanika Fluida). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; kerangka kerja terkait: kavitasi: gelembung uap runtuh mengikis permukaan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Mekanika Fluida — Bernoulli ditambah head loss untuk fluida nyata. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem diagram Moody mengaitkan faktor gesek dan kekasaran pipa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dengan pakem kavitasi: gelembung uap runtuh mengikis permukaan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: diagram Moody mengaitkan faktor gesek dan kekasaran pipa; kerangka kerja terkait: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Mekanika Fluida: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Bernoulli ditambah head loss untuk fluida nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem lapisan batas memisah di gradien tekanan melawan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli ditambah head loss untuk fluida nyata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: diagram Moody mengaitkan faktor gesek dan kekasaran pipa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem lapisan batas memisah di gradien tekanan melawan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kavitasi: gelembung uap runtuh mengikis permukaan; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Mekanika Fluida: Bernoulli ditambah head loss untuk fluida nyata. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kavitasi: gelembung uap runtuh mengikis permukaan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Darcy-Weisbach: rugi mayor gesekan, minor dari fitting; dimensi hitung terkait: bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Mekanika Fluida — kontinuitas: A1 V1 = A2 V2 pada aliran tak mampat tunak. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Bernoulli ditambah head loss untuk fluida nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem lapisan batas memisah di gradien tekanan melawan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Mekanika Fluida. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: fluida Non-Newtonian dan Aliran Dua Fasa: Reologi dan Pengantar CFD dengan pakem bilangan Reynolds Re = rho V D/mu: laminar di bawah ±2300; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
