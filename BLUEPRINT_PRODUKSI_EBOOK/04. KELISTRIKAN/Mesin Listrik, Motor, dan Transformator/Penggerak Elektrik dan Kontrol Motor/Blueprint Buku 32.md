<h1>Kontrol Torsi dan Kecepatan: Vector Control</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> FOC (field-oriented control); direct torque control (DTC); coordinate transformation (Clarke, Park); SVPWM (space vector PWM). TIDAK membahas vector control untuk DC motor (dibahas di Buku 30, rumpun Penggerak Elektrik dan Kontrol Motor)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (soft starter membatasi arus dan torsi saat start); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park); Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah; Penerapan coordinate transformation (Clarke, Park) pada kasus nyata; Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai coordinate transformation (Clarke — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok hubungan dasar coordinate transformation (Clarke pada subbab ini</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, coordinate transformation (Clarke, Park) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ke depan, hasilnya diteruskan ke "Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada coordinate transformation (Clarke, Park) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Pada akhir subbab, pembaca sanggup membedakan coordinate transformation (Clarke dari park) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme coordinate transformation (Clarke dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan coordinate transformation (Clarke, Park) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada coordinate transformation (Clarke, Park) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (soft starter membatasi arus dan torsi saat start); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan coordinate transformation (Clarke, Park) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok coordinate transformation (Clarke tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan coordinate transformation (Clarke dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada coordinate transformation (Clarke, Park) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kendali skalar menjaga rasio V/f tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Pada akhir subbab, pembaca sanggup membedakan coordinate transformation (Clarke dari park) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai coordinate transformation (Clarke dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: vektor tanpa sensor mengestimasi keadaan motor dari model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan coordinate transformation (Clarke, Park) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada coordinate transformation (Clarke, Park), kekeliruan khas pembaca adalah tertukar antara coordinate transformation (Clarke dan park), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai coordinate transformation (Clarke — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang coordinate transformation (Clarke dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — coordinate transformation (Clarke; park) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar FOC (field-oriented control)". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pertanyaan terbuka seputar FOC (field-oriented control)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui penerapan FOC (field-oriented control) pada kasus nyata; Batas keabsahan dan kegagalan model FOC (field-oriented control); Pertanyaan terbuka terkait FOC (field-oriented control); Teknik pengukuran yang terkait dengan FOC (field-oriented control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar FOC (field-oriented control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan FOC (field-oriented control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian pertanyaan terbuka seputar FOC (field-oriented control). Pada akhir subbab, pembaca sanggup membedakan FOC (field-oriented control) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar FOC (field-oriented control).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FOC (field-oriented control) pada kasus nyata dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FOC (field-oriented control) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FOC (field-oriented control) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FOC (field-oriented control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FOC (field-oriented control) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada FOC (field-oriented control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FOC (field-oriented control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FOC (field-oriented control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FOC (field-oriented control) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar FOC (field-oriented control). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FOC (field-oriented control) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FOC (field-oriented control) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar FOC (field-oriented control). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian pertanyaan terbuka seputar FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Pokok kegagalan model FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FOC (field-oriented control), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FOC (field-oriented control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FOC (field-oriented control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar FOC (field-oriented control) yang memuat FOC (field-oriented control): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada FOC (field-oriented control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FOC (field-oriented control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FOC (field-oriented control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan FOC (field-oriented control) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan FOC (field-oriented control) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian pertanyaan terbuka seputar FOC (field-oriented control). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FOC (field-oriented control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait FOC (field-oriented control) dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FOC (field-oriented control), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — FOC (field-oriented control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar FOC (field-oriented control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FOC (field-oriented control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FOC (field-oriented control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar FOC (field-oriented control) yang memuat FOC (field-oriented control): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada FOC (field-oriented control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FOC (field-oriented control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FOC (field-oriented control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar FOC (field-oriented control). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model FOC (field-oriented control)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian pertanyaan terbuka seputar FOC (field-oriented control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FOC (field-oriented control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan FOC (field-oriented control) dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FOC (field-oriented control), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FOC (field-oriented control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FOC (field-oriented control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar FOC (field-oriented control) yang memuat FOC (field-oriented control): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada FOC (field-oriented control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FOC (field-oriented control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FOC (field-oriented control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait FOC (field-oriented control)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada FOC (field-oriented control) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (vektor tanpa sensor mengestimasi keadaan motor dari model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian pertanyaan terbuka seputar FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam FOC (field-oriented control) dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FOC (field-oriented control) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — FOC (field-oriented control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar FOC (field-oriented control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FOC (field-oriented control) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FOC (field-oriented control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar FOC (field-oriented control) diambil kasus yang memuat FOC (field-oriented control), lalu FOC (field-oriented control) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FOC (field-oriented control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FOC (field-oriented control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") dan subbab berikutnya ("Sintesis sementara mengenai FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar FOC (field-oriented control) dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian pertanyaan terbuka seputar FOC (field-oriented control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FOC (field-oriented control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai FOC (field-oriented control) dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FOC (field-oriented control), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FOC (field-oriented control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FOC (field-oriented control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar FOC (field-oriented control) yang memuat FOC (field-oriented control): diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada FOC (field-oriented control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FOC (field-oriented control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FOC (field-oriented control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar FOC (field-oriented control) untuk dipakai pada bab berikutnya, "Teknik analisis terkait coordinate transformation (Clarke, Park)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik analisis terkait coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park); Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah; Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park); Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian teknik analisis terkait coordinate transformation (Clarke, Park). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai coordinate transformation (Clarke — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok hubungan dasar coordinate transformation (Clarke pada subbab ini</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, coordinate transformation (Clarke, Park) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait coordinate transformation (Clarke, Park). Ke depan, hasilnya diteruskan ke "Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada coordinate transformation (Clarke, Park) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (VFD mengatur kecepatan lewat frekuensi dan tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian teknik analisis terkait coordinate transformation (Clarke, Park). Pada akhir subbab, pembaca sanggup membedakan coordinate transformation (Clarke dari park) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait coordinate transformation (Clarke, Park).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada coordinate transformation (Clarke, Park) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait coordinate transformation (Clarke, Park). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian teknik analisis terkait coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok kegagalan model coordinate transformation (Clarke pada subbab ini</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian teknik analisis terkait coordinate transformation (Clarke, Park). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai coordinate transformation (Clarke — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — coordinate transformation (Clarke; park) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait coordinate transformation (Clarke, Park). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada coordinate transformation (Clarke, Park) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian teknik analisis terkait coordinate transformation (Clarke, Park). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai coordinate transformation (Clarke — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait coordinate transformation (Clarke, Park) diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan teknik analisis terkait coordinate transformation (Clarke, Park) dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian teknik analisis terkait coordinate transformation (Clarke, Park). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok coordinate transformation (Clarke tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — coordinate transformation (Clarke; park) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait coordinate transformation (Clarke, Park). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada coordinate transformation (Clarke, Park) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait coordinate transformation (Clarke, Park). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian teknik analisis terkait coordinate transformation (Clarke, Park). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok coordinate transformation (Clarke tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait coordinate transformation (Clarke, Park) diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait coordinate transformation (Clarke, Park) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai SVPWM (space vector PWM)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan teknik analisis terkait coordinate transformation (Clarke, Park) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti dan data mengenai SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SVPWM (space vector PWM); Bukti, data, dan contoh pendukung SVPWM (space vector PWM); Penerapan SVPWM (space vector PWM) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian bukti dan data mengenai SVPWM (space vector PWM). Pada akhir subbab, pembaca sanggup membedakan SVPWM (space vector PWM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SVPWM (space vector PWM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SVPWM (space vector PWM) dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — SVPWM (space vector PWM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai SVPWM (space vector PWM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SVPWM (space vector PWM) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai SVPWM (space vector PWM). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian bukti dan data mengenai SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SVPWM (space vector PWM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai SVPWM (space vector PWM). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kendali skalar menjaga rasio V/f tetap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian bukti dan data mengenai SVPWM (space vector PWM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SVPWM (space vector PWM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SVPWM (space vector PWM), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SVPWM (space vector PWM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SVPWM (space vector PWM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai SVPWM (space vector PWM) yang memuat SVPWM (space vector PWM): diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada SVPWM (space vector PWM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SVPWM (space vector PWM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SVPWM (space vector PWM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Penerapan SVPWM (space vector PWM) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SVPWM (space vector PWM) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan SVPWM (space vector PWM) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian bukti dan data mengenai SVPWM (space vector PWM). Pada akhir subbab, pembaca sanggup membedakan SVPWM (space vector PWM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SVPWM (space vector PWM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SVPWM (space vector PWM) pada kasus nyata dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SVPWM (space vector PWM) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SVPWM (space vector PWM), kekeliruan khas pembaca adalah tertukar antara SVPWM (space vector PWM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian bukti dan data mengenai SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SVPWM (space vector PWM) dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: vektor tanpa sensor mengestimasi keadaan motor dari model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan SVPWM (space vector PWM) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SVPWM (space vector PWM) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SVPWM (space vector PWM) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SVPWM (space vector PWM), kekeliruan khas pembaca adalah tertukar antara SVPWM (space vector PWM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian bukti dan data mengenai SVPWM (space vector PWM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SVPWM (space vector PWM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM) dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SVPWM (space vector PWM)") dan subbab berikutnya ("Sintesis sementara mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SVPWM (space vector PWM) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian bukti dan data mengenai SVPWM (space vector PWM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SVPWM (space vector PWM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SVPWM (space vector PWM) dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — SVPWM (space vector PWM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai SVPWM (space vector PWM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai SVPWM (space vector PWM) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada direct torque control (DTC)". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Besaran dan hubungan kunci pada direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui mekanisme direct torque control (DTC) langkah demi langkah; Bukti, data, dan contoh pendukung direct torque control (DTC); Penerapan direct torque control (DTC) pada kasus nyata; Pertanyaan terbuka terkait direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme direct torque control (DTC) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian besaran dan hubungan kunci pada direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme direct torque control (DTC) langkah demi langkah dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada direct torque control (DTC). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, direct torque control (DTC) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada direct torque control (DTC). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada direct torque control (DTC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada direct torque control (DTC). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian besaran dan hubungan kunci pada direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada direct torque control (DTC). Ruang subbab sebelumnya ("Mekanisme direct torque control (DTC) langkah demi langkah") dan subbab berikutnya ("Penerapan direct torque control (DTC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme direct torque control (DTC) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan direct torque control (DTC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan direct torque control (DTC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian besaran dan hubungan kunci pada direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan direct torque control (DTC) pada kasus nyata dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada direct torque control (DTC). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") dan subbab berikutnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada direct torque control (DTC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada direct torque control (DTC). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem soft starter membatasi arus dan torsi saat start, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian besaran dan hubungan kunci pada direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait direct torque control (DTC) dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan direct torque control (DTC) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan direct torque control (DTC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian besaran dan hubungan kunci pada direct torque control (DTC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok direct torque control (DTC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang direct torque control (DTC) dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — direct torque control (DTC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada direct torque control (DTC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada direct torque control (DTC). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait direct torque control (DTC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada direct torque control (DTC) dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian besaran dan hubungan kunci pada direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam direct torque control (DTC) dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada direct torque control (DTC) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai direct torque control (DTC)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bukti dan data mengenai direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar direct torque control (DTC); Bukti, data, dan contoh pendukung direct torque control (DTC); Salah tafsir yang lazim mengenai direct torque control (DTC); Pertanyaan terbuka terkait direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian bukti dan data mengenai direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Pokok hubungan dasar direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai direct torque control (DTC). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, direct torque control (DTC) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai direct torque control (DTC). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada direct torque control (DTC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (VFD mengatur kecepatan lewat frekuensi dan tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian bukti dan data mengenai direct torque control (DTC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok direct torque control (DTC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai direct torque control (DTC). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar direct torque control (DTC)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai direct torque control (DTC) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian bukti dan data mengenai direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai direct torque control (DTC) dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (direct torque control (DTC)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai direct torque control (DTC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai direct torque control (DTC). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") dan subbab berikutnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada direct torque control (DTC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai direct torque control (DTC). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian bukti dan data mengenai direct torque control (DTC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok direct torque control (DTC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait direct torque control (DTC) dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (direct torque control (DTC)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai direct torque control (DTC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian bukti dan data mengenai direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam direct torque control (DTC) dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — direct torque control (DTC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai direct torque control (DTC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai direct torque control (DTC). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai direct torque control (DTC) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan SVPWM (space vector PWM)". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar SVPWM (space vector PWM); Bukti, data, dan contoh pendukung SVPWM (space vector PWM); Pertanyaan terbuka terkait SVPWM (space vector PWM); Sejarah singkat pemahaman tentang SVPWM (space vector PWM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian contoh penerapan gagasan SVPWM (space vector PWM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SVPWM (space vector PWM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SVPWM (space vector PWM) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan SVPWM (space vector PWM). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SVPWM (space vector PWM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan SVPWM (space vector PWM). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor loop tertutup: akurasi torsi di atas 95%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian contoh penerapan gagasan SVPWM (space vector PWM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SVPWM (space vector PWM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan SVPWM (space vector PWM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan SVPWM (space vector PWM) dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian contoh penerapan gagasan SVPWM (space vector PWM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SVPWM (space vector PWM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SVPWM (space vector PWM) dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan SVPWM (space vector PWM). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan SVPWM (space vector PWM) dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian contoh penerapan gagasan SVPWM (space vector PWM). Pada akhir subbab, pembaca sanggup membedakan SVPWM (space vector PWM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan SVPWM (space vector PWM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SVPWM (space vector PWM) dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan SVPWM (space vector PWM) dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian contoh penerapan gagasan SVPWM (space vector PWM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SVPWM (space vector PWM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM) dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SVPWM (space vector PWM)") dan subbab berikutnya ("Sintesis sementara mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan SVPWM (space vector PWM) dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian contoh penerapan gagasan SVPWM (space vector PWM). Pada akhir subbab, pembaca sanggup membedakan SVPWM (space vector PWM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan SVPWM (space vector PWM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SVPWM (space vector PWM) dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan SVPWM (space vector PWM). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan SVPWM (space vector PWM) untuk dipakai pada bab berikutnya, "Model teoretis untuk direct torque control (DTC)". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Model teoretis untuk direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian direct torque control (DTC) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung direct torque control (DTC); Penerapan direct torque control (DTC) pada kasus nyata; Salah tafsir yang lazim mengenai direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian model teoretis untuk direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian direct torque control (DTC) dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — direct torque control (DTC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk direct torque control (DTC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, direct torque control (DTC) meletakkan bekal bagi seluruh rangkaian model teoretis untuk direct torque control (DTC). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk direct torque control (DTC) dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian model teoretis untuk direct torque control (DTC). Pada akhir subbab, pembaca sanggup membedakan direct torque control (DTC) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk direct torque control (DTC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — direct torque control (DTC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk direct torque control (DTC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem kendali skalar menjaga rasio V/f tetap diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk direct torque control (DTC). Ruang subbab sebelumnya ("Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan direct torque control (DTC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan direct torque control (DTC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan direct torque control (DTC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian model teoretis untuk direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan direct torque control (DTC) pada kasus nyata dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk direct torque control (DTC) dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada direct torque control (DTC), kekeliruan khas pembaca adalah tertukar antara direct torque control (DTC) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian model teoretis untuk direct torque control (DTC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok direct torque control (DTC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai direct torque control (DTC) dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan direct torque control (DTC) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan direct torque control (DTC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk direct torque control (DTC) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada direct torque control (DTC), kekeliruan khas pembaca adalah tertukar antara direct torque control (DTC) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian model teoretis untuk direct torque control (DTC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok direct torque control (DTC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan direct torque control (DTC) dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk direct torque control (DTC). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") dan subbab berikutnya ("Sintesis sementara mengenai direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada direct torque control (DTC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (VFD mengatur kecepatan lewat frekuensi dan tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian model teoretis untuk direct torque control (DTC). Pada akhir subbab, pembaca sanggup membedakan direct torque control (DTC) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk direct torque control (DTC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai direct torque control (DTC) dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk direct torque control (DTC). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk direct torque control (DTC) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar direct torque control (DTC)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk direct torque control (DTC) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian direct torque control (DTC) dan kedudukannya dalam bab ini; Mekanisme direct torque control (DTC) langkah demi langkah; Salah tafsir yang lazim mengenai direct torque control (DTC); Pertanyaan terbuka terkait direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pertanyaan terbuka seputar direct torque control (DTC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok direct torque control (DTC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (direct torque control (DTC)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar direct torque control (DTC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab berikutnya ("Mekanisme direct torque control (DTC) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, direct torque control (DTC) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar direct torque control (DTC). Ke depan, hasilnya diteruskan ke "Mekanisme direct torque control (DTC) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme direct torque control (DTC) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pertanyaan terbuka seputar direct torque control (DTC). Pada akhir subbab, pembaca sanggup membedakan direct torque control (DTC) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar direct torque control (DTC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme direct torque control (DTC) langkah demi langkah dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab sebelumnya ("Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada direct torque control (DTC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kendali skalar menjaga rasio V/f tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pertanyaan terbuka seputar direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — direct torque control (DTC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar direct torque control (DTC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab sebelumnya ("Mekanisme direct torque control (DTC) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme direct torque control (DTC) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada direct torque control (DTC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar direct torque control (DTC). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor loop tertutup: akurasi torsi di atas 95%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pertanyaan terbuka seputar direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pertanyaan terbuka seputar direct torque control (DTC). Pada akhir subbab, pembaca sanggup membedakan direct torque control (DTC) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar direct torque control (DTC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait direct torque control (DTC)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar direct torque control (DTC) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pertanyaan terbuka seputar direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (direct torque control (DTC)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar direct torque control (DTC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar direct torque control (DTC) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang FOC (field-oriented control)". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada direct torque control (DTC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar direct torque control (DTC). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sejarah perkembangan pemahaman tentang FOC (field-oriented control)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian FOC (field-oriented control) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar FOC (field-oriented control); Bukti, data, dan contoh pendukung FOC (field-oriented control); Penerapan FOC (field-oriented control) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang FOC (field-oriented control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian FOC (field-oriented control) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang FOC (field-oriented control). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FOC (field-oriented control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian FOC (field-oriented control) dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FOC (field-oriented control) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FOC (field-oriented control) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FOC (field-oriented control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FOC (field-oriented control) dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada FOC (field-oriented control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FOC (field-oriented control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FOC (field-oriented control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FOC (field-oriented control) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FOC (field-oriented control) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Pokok hubungan dasar FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FOC (field-oriented control) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — FOC (field-oriented control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang FOC (field-oriented control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FOC (field-oriented control) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FOC (field-oriented control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang FOC (field-oriented control) diambil kasus yang memuat FOC (field-oriented control), lalu FOC (field-oriented control) dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FOC (field-oriented control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FOC (field-oriented control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ruang subbab sebelumnya ("Pengertian FOC (field-oriented control) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian FOC (field-oriented control) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang FOC (field-oriented control) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FOC (field-oriented control), kekeliruan khas pembaca adalah tertukar antara FOC (field-oriented control) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang FOC (field-oriented control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FOC (field-oriented control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FOC (field-oriented control) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FOC (field-oriented control) diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FOC (field-oriented control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FOC (field-oriented control) dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada FOC (field-oriented control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FOC (field-oriented control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FOC (field-oriented control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar FOC (field-oriented control)") dan subbab berikutnya ("Penerapan FOC (field-oriented control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan FOC (field-oriented control) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FOC (field-oriented control) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan FOC (field-oriented control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FOC (field-oriented control) pada kasus nyata dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FOC (field-oriented control) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — FOC (field-oriented control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FOC (field-oriented control) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FOC (field-oriented control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang FOC (field-oriented control) diambil kasus yang memuat FOC (field-oriented control), lalu FOC (field-oriented control) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FOC (field-oriented control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FOC (field-oriented control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung FOC (field-oriented control)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang FOC (field-oriented control) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FOC (field-oriented control), kekeliruan khas pembaca adalah tertukar antara FOC (field-oriented control) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FOC (field-oriented control) dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FOC (field-oriented control) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — FOC (field-oriented control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FOC (field-oriented control) diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FOC (field-oriented control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FOC (field-oriented control) dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada FOC (field-oriented control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FOC (field-oriented control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FOC (field-oriented control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ruang subbab sebelumnya ("Penerapan FOC (field-oriented control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan FOC (field-oriented control) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang FOC (field-oriented control) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang FOC (field-oriented control)". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FOC (field-oriented control) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang FOC (field-oriented control)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar FOC (field-oriented control); Penerapan FOC (field-oriented control) pada kasus nyata; Salah tafsir yang lazim mengenai FOC (field-oriented control); Sejarah singkat pemahaman tentang FOC (field-oriented control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang FOC (field-oriented control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian batas keabsahan uraian tentang FOC (field-oriented control). Pada akhir subbab, pembaca sanggup membedakan FOC (field-oriented control) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang FOC (field-oriented control).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Pokok hubungan dasar FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FOC (field-oriented control), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FOC (field-oriented control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FOC (field-oriented control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang FOC (field-oriented control) yang memuat FOC (field-oriented control): diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada FOC (field-oriented control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FOC (field-oriented control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FOC (field-oriented control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan FOC (field-oriented control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FOC (field-oriented control) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang FOC (field-oriented control). Ke depan, hasilnya diteruskan ke "Penerapan FOC (field-oriented control) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada FOC (field-oriented control) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (vektor tanpa sensor mengestimasi keadaan motor dari model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan FOC (field-oriented control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian batas keabsahan uraian tentang FOC (field-oriented control). Pada akhir subbab, pembaca sanggup membedakan FOC (field-oriented control) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang FOC (field-oriented control).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FOC (field-oriented control) pada kasus nyata dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FOC (field-oriented control) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor loop tertutup: akurasi torsi di atas 95%. Pembaca dikenalkan pada kosakata pokoknya — FOC (field-oriented control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang FOC (field-oriented control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FOC (field-oriented control) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FOC (field-oriented control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang FOC (field-oriented control) diambil kasus yang memuat FOC (field-oriented control), lalu FOC (field-oriented control) dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FOC (field-oriented control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FOC (field-oriented control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar FOC (field-oriented control)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang FOC (field-oriented control) dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FOC (field-oriented control), kekeliruan khas pembaca adalah tertukar antara FOC (field-oriented control) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian batas keabsahan uraian tentang FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai FOC (field-oriented control) dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FOC (field-oriented control) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FOC (field-oriented control) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FOC (field-oriented control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang FOC (field-oriented control) diambil kasus yang memuat FOC (field-oriented control), lalu FOC (field-oriented control) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FOC (field-oriented control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FOC (field-oriented control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan FOC (field-oriented control) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan FOC (field-oriented control) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang FOC (field-oriented control) dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FOC (field-oriented control), kekeliruan khas pembaca adalah tertukar antara FOC (field-oriented control) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian batas keabsahan uraian tentang FOC (field-oriented control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FOC (field-oriented control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FOC (field-oriented control) dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FOC (field-oriented control) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FOC (field-oriented control) bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FOC (field-oriented control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang FOC (field-oriented control) diambil kasus yang memuat FOC (field-oriented control), lalu FOC (field-oriented control) dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FOC (field-oriented control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FOC (field-oriented control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai FOC (field-oriented control)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang FOC (field-oriented control) dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian batas keabsahan uraian tentang FOC (field-oriented control). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FOC (field-oriented control) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan FOC (field-oriented control) dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FOC (field-oriented control) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — FOC (field-oriented control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang FOC (field-oriented control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FOC (field-oriented control) bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FOC (field-oriented control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang FOC (field-oriented control) diambil kasus yang memuat FOC (field-oriented control), lalu FOC (field-oriented control) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FOC (field-oriented control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FOC (field-oriented control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang FOC (field-oriented control). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang FOC (field-oriented control) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang FOC (field-oriented control) dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FOC (field-oriented control), kekeliruan khas pembaca adalah tertukar antara FOC (field-oriented control) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini; Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah; Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park); Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Pada akhir subbab, pembaca sanggup membedakan coordinate transformation (Clarke dari park) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem kendali skalar menjaga rasio V/f tetap diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, coordinate transformation (Clarke, Park) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Ke depan, hasilnya diteruskan ke "Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada coordinate transformation (Clarke, Park) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (vektor loop tertutup: akurasi torsi di atas 95%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai coordinate transformation (Clarke — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada coordinate transformation (Clarke, Park) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok coordinate transformation (Clarke tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) untuk dipakai pada bab berikutnya, "Pendalaman: coordinate transformation (Clarke, Park)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendalaman: coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui mekanisme coordinate transformation (Clarke, Park) langkah demi langkah; Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park); Penerapan coordinate transformation (Clarke, Park) pada kasus nyata; Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian pendalaman: coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme coordinate transformation (Clarke dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada pendalaman: coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, coordinate transformation (Clarke, Park) meletakkan bekal bagi seluruh rangkaian pendalaman: coordinate transformation (Clarke, Park). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada coordinate transformation (Clarke, Park) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: coordinate transformation (Clarke, Park). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian pendalaman: coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung coordinate transformation (Clarke pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") dan subbab berikutnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan coordinate transformation (Clarke, Park) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan coordinate transformation (Clarke, Park) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian pendalaman: coordinate transformation (Clarke, Park). Pada akhir subbab, pembaca sanggup membedakan coordinate transformation (Clarke dari park) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: coordinate transformation (Clarke, Park).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan coordinate transformation (Clarke dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada pendalaman: coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada coordinate transformation (Clarke, Park) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: coordinate transformation (Clarke, Park). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem soft starter membatasi arus dan torsi saat start, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian pendalaman: coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai coordinate transformation (Clarke dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: coordinate transformation (Clarke, Park) diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan coordinate transformation (Clarke, Park) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pendalaman: coordinate transformation (Clarke, Park) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada coordinate transformation (Clarke, Park), kekeliruan khas pembaca adalah tertukar antara coordinate transformation (Clarke dan park), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian pendalaman: coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai coordinate transformation (Clarke dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada pendalaman: coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: coordinate transformation (Clarke, Park) untuk dipakai pada bab berikutnya, "Studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini; Penerapan coordinate transformation (Clarke, Park) pada kasus nyata; Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park); Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai coordinate transformation (Clarke — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor loop tertutup: akurasi torsi di atas 95%. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: kendali skalar menjaga rasio V/f tetap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Ruang subbab berikutnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, coordinate transformation (Clarke, Park) meletakkan bekal bagi seluruh rangkaian studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan coordinate transformation (Clarke, Park) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan coordinate transformation (Clarke, Park) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — coordinate transformation (Clarke; park) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada coordinate transformation (Clarke, Park) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan coordinate transformation (Clarke dari park) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — coordinate transformation (Clarke; park) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: vektor tanpa sensor mengestimasi keadaan motor dari model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan coordinate transformation (Clarke, Park) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai coordinate transformation (Clarke — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: vektor tanpa sensor mengestimasi keadaan motor dari model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada coordinate transformation (Clarke, Park), kekeliruan khas pembaca adalah tertukar antara coordinate transformation (Clarke dan park), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok coordinate transformation (Clarke tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Sintesis sementara mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem kendali skalar menjaga rasio V/f tetap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: coordinate transformation (Clarke, Park) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada coordinate transformation (Clarke, Park) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal coordinate transformation (Clarke, Park) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata diambil kasus yang memuat coordinate transformation (Clarke, lalu coordinate transformation (Clarke, Park) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data coordinate transformation (Clarke dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga coordinate transformation (Clarke, Park) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park); Pertanyaan terbuka terkait coordinate transformation (Clarke, Park); Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park); Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung coordinate transformation (Clarke pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Ruang subbab berikutnya ("Pertanyaan terbuka terkait coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, coordinate transformation (Clarke, Park) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait coordinate transformation (Clarke dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Pada akhir subbab, pembaca sanggup membedakan coordinate transformation (Clarke dari park) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan coordinate transformation (Clarke dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada coordinate transformation (Clarke, Park) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kendali skalar menjaga rasio V/f tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti coordinate transformation (Clarke, Park) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — coordinate transformation (Clarke; park) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur coordinate transformation (Clarke, Park) diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi coordinate transformation (Clarke, Park) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus coordinate transformation (Clarke dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada coordinate transformation (Clarke, Park), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data coordinate transformation (Clarke yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang coordinate transformation (Clarke, Park) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Sintesis sementara mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai coordinate transformation (Clarke, Park)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil coordinate transformation (Clarke, Park) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan coordinate transformation (Clarke, Park) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil coordinate transformation (Clarke dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai coordinate transformation (Clarke dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah coordinate transformation (Clarke, Park), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (coordinate transformation (Clarke; park)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks coordinate transformation (Clarke, Park).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada coordinate transformation (Clarke, Park), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) yang memuat coordinate transformation (Clarke: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga diterapkan pada coordinate transformation (Clarke, Park) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada coordinate transformation (Clarke diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada coordinate transformation (Clarke, Park), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)" sebagai bekal masuk; tanpa bekal itu, coordinate transformation (Clarke, Park) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) untuk dipakai pada bab berikutnya, "Pendalaman: direct torque control (DTC)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar direct torque control (DTC); Penerapan direct torque control (DTC) pada kasus nyata; Batas keabsahan dan kegagalan model direct torque control (DTC); Sejarah singkat pemahaman tentang direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pendalaman: direct torque control (DTC). Pada akhir subbab, pembaca sanggup membedakan direct torque control (DTC) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: direct torque control (DTC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: direct torque control (DTC)</li>
    <li>Pokok hubungan dasar direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — direct torque control (DTC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: direct torque control (DTC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem vektor tanpa sensor mengestimasi keadaan motor dari model diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: direct torque control (DTC). Ruang subbab berikutnya ("Penerapan direct torque control (DTC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, direct torque control (DTC) meletakkan bekal bagi seluruh rangkaian pendalaman: direct torque control (DTC). Ke depan, hasilnya diteruskan ke "Penerapan direct torque control (DTC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada direct torque control (DTC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan direct torque control (DTC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pendalaman: direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan direct torque control (DTC) pada kasus nyata dalam pendalaman: direct torque control (DTC)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: direct torque control (DTC). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar direct torque control (DTC)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada direct torque control (DTC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: direct torque control (DTC). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem vektor tanpa sensor mengestimasi keadaan motor dari model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pendalaman: direct torque control (DTC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok direct torque control (DTC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: direct torque control (DTC)</li>
    <li>Pokok kegagalan model direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah direct torque control (DTC), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks direct torque control (DTC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada direct torque control (DTC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: direct torque control (DTC) yang memuat direct torque control (DTC): diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada direct torque control (DTC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada direct torque control (DTC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada direct torque control (DTC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: direct torque control (DTC). Ruang subbab sebelumnya ("Penerapan direct torque control (DTC) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan direct torque control (DTC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pendalaman: direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang direct torque control (DTC) dalam pendalaman: direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — direct torque control (DTC) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: direct torque control (DTC). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem vektor tanpa sensor mengestimasi keadaan motor dari model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: direct torque control (DTC). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model direct torque control (DTC)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pendalaman: direct torque control (DTC) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian pendalaman: direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan direct torque control (DTC) dalam pendalaman: direct torque control (DTC)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Unsur istilah yang menyusunnya (direct torque control (DTC)) diurai lebih dulu, sebab kekeliruan pada pendalaman: direct torque control (DTC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: direct torque control (DTC) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang direct torque control (DTC)". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada direct torque control (DTC) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: direct torque control (DTC). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem soft starter membatasi arus dan torsi saat start, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian direct torque control (DTC) dan kedudukannya dalam bab ini; Mekanisme direct torque control (DTC) langkah demi langkah; Penerapan direct torque control (DTC) pada kasus nyata; Batas keabsahan dan kegagalan model direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian salah tafsir yang lazim tentang direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian direct torque control (DTC) dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang direct torque control (DTC). Ruang subbab berikutnya ("Mekanisme direct torque control (DTC) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, direct torque control (DTC) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang direct torque control (DTC). Ke depan, hasilnya diteruskan ke "Mekanisme direct torque control (DTC) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme direct torque control (DTC) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian salah tafsir yang lazim tentang direct torque control (DTC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok direct torque control (DTC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme direct torque control (DTC) langkah demi langkah dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (direct torque control (DTC)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang direct torque control (DTC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem VFD mengatur kecepatan lewat frekuensi dan tegangan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan direct torque control (DTC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan direct torque control (DTC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang direct torque control (DTC) dengan pakem soft starter membatasi arus dan torsi saat start; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada direct torque control (DTC), kekeliruan khas pembaca adalah tertukar antara direct torque control (DTC) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan direct torque control (DTC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian salah tafsir yang lazim tentang direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan direct torque control (DTC) pada kasus nyata dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang direct torque control (DTC). Ruang subbab sebelumnya ("Mekanisme direct torque control (DTC) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme direct torque control (DTC) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang direct torque control (DTC) dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada direct torque control (DTC), kekeliruan khas pembaca adalah tertukar antara direct torque control (DTC) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian salah tafsir yang lazim tentang direct torque control (DTC). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai direct torque control (DTC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Pokok kegagalan model direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: vektor loop tertutup: akurasi torsi di atas 95%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan direct torque control (DTC) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan direct torque control (DTC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang direct torque control (DTC) dengan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian salah tafsir yang lazim tentang direct torque control (DTC). Pada akhir subbab, pembaca sanggup membedakan direct torque control (DTC) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang direct torque control (DTC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait direct torque control (DTC) dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti direct torque control (DTC) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — direct torque control (DTC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang direct torque control (DTC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur direct torque control (DTC) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi direct torque control (DTC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus direct torque control (DTC) dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada direct torque control (DTC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data direct torque control (DTC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang direct torque control (DTC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang direct torque control (DTC). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model direct torque control (DTC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam direct torque control (DTC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem VFD mengatur kecepatan lewat frekuensi dan tegangan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil direct torque control (DTC) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu direct torque control (DTC) secara tepat dalam rangkaian salah tafsir yang lazim tentang direct torque control (DTC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil direct torque control (DTC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam direct torque control (DTC) dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: direct torque control (DTC) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (direct torque control (DTC)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang direct torque control (DTC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada direct torque control (DTC) bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal direct torque control (DTC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang direct torque control (DTC) diambil kasus yang memuat direct torque control (DTC), lalu direct torque control (DTC) dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data direct torque control (DTC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga direct torque control (DTC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang direct torque control (DTC). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait direct torque control (DTC)" sebagai bekal masuk; tanpa bekal itu, direct torque control (DTC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang direct torque control (DTC) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami SVPWM (space vector PWM)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang direct torque control (DTC) dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar SVPWM (space vector PWM); Penerapan SVPWM (space vector PWM) pada kasus nyata; Batas keabsahan dan kegagalan model SVPWM (space vector PWM); Pertanyaan terbuka terkait SVPWM (space vector PWM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Pada akhir subbab, pembaca sanggup membedakan SVPWM (space vector PWM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan SVPWM (space vector PWM) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SVPWM (space vector PWM) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Ke depan, hasilnya diteruskan ke "Penerapan SVPWM (space vector PWM) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SVPWM (space vector PWM) dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SVPWM (space vector PWM), kekeliruan khas pembaca adalah tertukar antara SVPWM (space vector PWM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan SVPWM (space vector PWM) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SVPWM (space vector PWM) pada kasus nyata dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SVPWM (space vector PWM), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — SVPWM (space vector PWM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SVPWM (space vector PWM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SVPWM (space vector PWM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SVPWM (space vector PWM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SVPWM (space vector PWM) yang memuat SVPWM (space vector PWM): diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada SVPWM (space vector PWM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SVPWM (space vector PWM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SVPWM (space vector PWM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SVPWM (space vector PWM) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Pokok kegagalan model SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Ruang subbab sebelumnya ("Penerapan SVPWM (space vector PWM) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SVPWM (space vector PWM) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor tanpa sensor mengestimasi keadaan motor dari model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SVPWM (space vector PWM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SVPWM (space vector PWM) dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SVPWM (space vector PWM), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SVPWM (space vector PWM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SVPWM (space vector PWM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SVPWM (space vector PWM) yang memuat SVPWM (space vector PWM): diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada SVPWM (space vector PWM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SVPWM (space vector PWM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SVPWM (space vector PWM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SVPWM (space vector PWM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem soft starter membatasi arus dan torsi saat start dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM) dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami SVPWM (space vector PWM) untuk dipakai pada bab berikutnya, "Mekanisme di balik SVPWM (space vector PWM)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SVPWM (space vector PWM) dengan pakem vektor tanpa sensor mengestimasi keadaan motor dari model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Mekanisme di balik SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar SVPWM (space vector PWM); Mekanisme SVPWM (space vector PWM) langkah demi langkah; Bukti, data, dan contoh pendukung SVPWM (space vector PWM); Salah tafsir yang lazim mengenai SVPWM (space vector PWM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian mekanisme di balik SVPWM (space vector PWM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SVPWM (space vector PWM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab berikutnya ("Mekanisme SVPWM (space vector PWM) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SVPWM (space vector PWM) meletakkan bekal bagi seluruh rangkaian mekanisme di balik SVPWM (space vector PWM). Ke depan, hasilnya diteruskan ke "Mekanisme SVPWM (space vector PWM) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik SVPWM (space vector PWM) dengan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SVPWM (space vector PWM), kekeliruan khas pembaca adalah tertukar antara SVPWM (space vector PWM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme SVPWM (space vector PWM) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian mekanisme di balik SVPWM (space vector PWM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SVPWM (space vector PWM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SVPWM (space vector PWM) langkah demi langkah dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — SVPWM (space vector PWM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik SVPWM (space vector PWM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem kendali skalar menjaga rasio V/f tetap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik SVPWM (space vector PWM) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SVPWM (space vector PWM), kekeliruan khas pembaca adalah tertukar antara SVPWM (space vector PWM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian mekanisme di balik SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem kendali skalar menjaga rasio V/f tetap pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab sebelumnya ("Mekanisme SVPWM (space vector PWM) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SVPWM (space vector PWM) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian mekanisme di balik SVPWM (space vector PWM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SVPWM (space vector PWM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SVPWM (space vector PWM) dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SVPWM (space vector PWM), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SVPWM (space vector PWM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SVPWM (space vector PWM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik SVPWM (space vector PWM) yang memuat SVPWM (space vector PWM): diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada SVPWM (space vector PWM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SVPWM (space vector PWM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SVPWM (space vector PWM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SVPWM (space vector PWM) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kendali skalar menjaga rasio V/f tetap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian mekanisme di balik SVPWM (space vector PWM). Pada akhir subbab, pembaca sanggup membedakan SVPWM (space vector PWM) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik SVPWM (space vector PWM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SVPWM (space vector PWM) dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Unsur istilah yang menyusunnya (SVPWM (space vector PWM)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik SVPWM (space vector PWM) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem vektor tanpa sensor mengestimasi keadaan motor dari model pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SVPWM (space vector PWM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SVPWM (space vector PWM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik SVPWM (space vector PWM). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian mekanisme di balik SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM) dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik SVPWM (space vector PWM) untuk dipakai pada bab berikutnya, "Model teoretis untuk FOC (field-oriented control)". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Model teoretis untuk FOC (field-oriented control)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui bukti, data, dan contoh pendukung FOC (field-oriented control); Penerapan FOC (field-oriented control) pada kasus nyata; Batas keabsahan dan kegagalan model FOC (field-oriented control); Teknik pengukuran yang terkait dengan FOC (field-oriented control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk FOC (field-oriented control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian model teoretis untuk FOC (field-oriented control). Pada akhir subbab, pembaca sanggup membedakan FOC (field-oriented control) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk FOC (field-oriented control).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FOC (field-oriented control) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — FOC (field-oriented control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk FOC (field-oriented control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FOC (field-oriented control) diringkas oleh pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FOC (field-oriented control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FOC (field-oriented control) dari awal sampai akhir: rumusan soal, penerapan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan pada FOC (field-oriented control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FOC (field-oriented control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FOC (field-oriented control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk FOC (field-oriented control). Ruang subbab berikutnya ("Penerapan FOC (field-oriented control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FOC (field-oriented control) meletakkan bekal bagi seluruh rangkaian model teoretis untuk FOC (field-oriented control). Ke depan, hasilnya diteruskan ke "Penerapan FOC (field-oriented control) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FOC (field-oriented control) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan FOC (field-oriented control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian model teoretis untuk FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FOC (field-oriented control) pada kasus nyata dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FOC (field-oriented control), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Istilah penyusunnya — FOC (field-oriented control) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk FOC (field-oriented control). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FOC (field-oriented control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FOC (field-oriented control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk FOC (field-oriented control) yang memuat FOC (field-oriented control): diketahui dan ditanyakan ditulis lebih dulu, pakem kendali skalar menjaga rasio V/f tetap diterapkan pada FOC (field-oriented control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FOC (field-oriented control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FOC (field-oriented control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung FOC (field-oriented control)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada FOC (field-oriented control) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (VFD mengatur kecepatan lewat frekuensi dan tegangan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian model teoretis untuk FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Pokok kegagalan model FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FOC (field-oriented control) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — FOC (field-oriented control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk FOC (field-oriented control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FOC (field-oriented control) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FOC (field-oriented control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FOC (field-oriented control) dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada FOC (field-oriented control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FOC (field-oriented control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FOC (field-oriented control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Penerapan FOC (field-oriented control) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan FOC (field-oriented control) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FOC (field-oriented control) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian model teoretis untuk FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan FOC (field-oriented control) dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FOC (field-oriented control) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FOC (field-oriented control) diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FOC (field-oriented control) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FOC (field-oriented control) dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada FOC (field-oriented control), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FOC (field-oriented control) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FOC (field-oriented control) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model FOC (field-oriented control)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem kendali skalar menjaga rasio V/f tetap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FOC (field-oriented control) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FOC (field-oriented control) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk FOC (field-oriented control). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian model teoretis untuk FOC (field-oriented control). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FOC (field-oriented control) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam FOC (field-oriented control) dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FOC (field-oriented control) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — vektor tanpa sensor mengestimasi keadaan motor dari model. Unsur istilah yang menyusunnya (FOC (field-oriented control)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk FOC (field-oriented control) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FOC (field-oriented control) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FOC (field-oriented control) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk FOC (field-oriented control) diambil kasus yang memuat FOC (field-oriented control), lalu FOC (field-oriented control) dikerjakan mengikuti pakem soft starter membatasi arus dan torsi saat start sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FOC (field-oriented control) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FOC (field-oriented control) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") dan subbab berikutnya ("Sintesis sementara mengenai FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai FOC (field-oriented control)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk FOC (field-oriented control) dengan pakem vektor loop tertutup: akurasi torsi di atas 95%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FOC (field-oriented control) secara tepat dalam rangkaian model teoretis untuk FOC (field-oriented control). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FOC (field-oriented control) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai FOC (field-oriented control) dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FOC (field-oriented control), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor tanpa sensor mengestimasi keadaan motor dari model. Pembaca dikenalkan pada kosakata pokoknya — FOC (field-oriented control) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk FOC (field-oriented control), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FOC (field-oriented control).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FOC (field-oriented control), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk FOC (field-oriented control) yang memuat FOC (field-oriented control): diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada FOC (field-oriented control) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FOC (field-oriented control) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FOC (field-oriented control), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)" sebagai bekal masuk; tanpa bekal itu, FOC (field-oriented control) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk FOC (field-oriented control) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SVPWM (space vector PWM); Pertanyaan terbuka terkait SVPWM (space vector PWM); Sejarah singkat pemahaman tentang SVPWM (space vector PWM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SVPWM (space vector PWM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SVPWM (space vector PWM), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: vektor tanpa sensor mengestimasi keadaan motor dari model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SVPWM (space vector PWM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SVPWM (space vector PWM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) yang memuat SVPWM (space vector PWM): diketahui dan ditanyakan ditulis lebih dulu, pakem VFD mengatur kecepatan lewat frekuensi dan tegangan diterapkan pada SVPWM (space vector PWM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SVPWM (space vector PWM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SVPWM (space vector PWM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SVPWM (space vector PWM) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor loop tertutup: akurasi torsi di atas 95% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SVPWM (space vector PWM) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SVPWM (space vector PWM) dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — SVPWM (space vector PWM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SVPWM (space vector PWM) bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SVPWM (space vector PWM) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) diambil kasus yang memuat SVPWM (space vector PWM), lalu SVPWM (space vector PWM) dikerjakan mengikuti pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SVPWM (space vector PWM) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SVPWM (space vector PWM) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SVPWM (space vector PWM), kekeliruan khas pembaca adalah tertukar antara SVPWM (space vector PWM) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SVPWM (space vector PWM), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kendali skalar menjaga rasio V/f tetap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SVPWM (space vector PWM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SVPWM (space vector PWM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) yang memuat SVPWM (space vector PWM): diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada SVPWM (space vector PWM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SVPWM (space vector PWM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SVPWM (space vector PWM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: vektor loop tertutup: akurasi torsi di atas 95%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem soft starter membatasi arus dan torsi saat start; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SVPWM (space vector PWM) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SVPWM (space vector PWM) sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: kendali skalar menjaga rasio V/f tetap. Pembaca dikenalkan pada kosakata pokoknya — SVPWM (space vector PWM) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SVPWM (space vector PWM) diringkas oleh pakem kelompok berikut: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SVPWM (space vector PWM) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SVPWM (space vector PWM) dari awal sampai akhir: rumusan soal, penerapan pakem soft starter membatasi arus dan torsi saat start pada SVPWM (space vector PWM), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SVPWM (space vector PWM) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SVPWM (space vector PWM) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SVPWM (space vector PWM)") dan subbab berikutnya ("Sintesis sementara mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SVPWM (space vector PWM)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem vektor loop tertutup: akurasi torsi di atas 95%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SVPWM (space vector PWM) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SVPWM (space vector PWM) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SVPWM (space vector PWM) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SVPWM (space vector PWM) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SVPWM (space vector PWM), dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga. Istilah penyusunnya — SVPWM (space vector PWM) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SVPWM (space vector PWM).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SVPWM (space vector PWM), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) yang memuat SVPWM (space vector PWM): diketahui dan ditanyakan ditulis lebih dulu, pakem kendali skalar menjaga rasio V/f tetap diterapkan pada SVPWM (space vector PWM) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SVPWM (space vector PWM) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SVPWM (space vector PWM), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)" sebagai bekal masuk; tanpa bekal itu, SVPWM (space vector PWM) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem VFD mengatur kecepatan lewat frekuensi dan tegangan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: vektor loop tertutup: akurasi torsi di atas 95%. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem soft starter membatasi arus dan torsi saat start diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Penggerak Elektrik dan Kontrol Motor: soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: VFD mengatur kecepatan lewat frekuensi dan tegangan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem vektor loop tertutup: akurasi torsi di atas 95% pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem VFD mengatur kecepatan lewat frekuensi dan tegangan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: soft starter membatasi arus dan torsi saat start. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Penggerak Elektrik dan Kontrol Motor — soft starter membatasi arus dan torsi saat start. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: VFD mengatur kecepatan lewat frekuensi dan tegangan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem vektor loop tertutup: akurasi torsi di atas 95% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control dengan pakem kendali skalar menjaga rasio V/f tetap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Penggerak Elektrik dan Kontrol Motor: VFD mengatur kecepatan lewat frekuensi dan tegangan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: soft starter membatasi arus dan torsi saat start. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem vektor loop tertutup: akurasi torsi di atas 95% diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Penggerak Elektrik dan Kontrol Motor. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem vektor tanpa sensor mengestimasi keadaan motor dari model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
