<h1>Ruang Keadaan: Controllability, Observability, dan Pole Placement</h1>

<h2>Daftar Bab Buku 75</h2>

<p><strong>Batas Cakupan:</strong> Representasi ruang keadaan: controllable dan observable canonical form; uji controllability dan observability (kriteria Kalman); dekomposisi Kalman pengantar; state transition matrix dan penyelesaian persamaan keadaan; desain regulator dengan pole placement; observer Luenberger dan pemisahan prinsip; estimasi dan estimasi penuh; regulator otonom dan servo (tracking reference) pengantar; keterbatasan pengukuran (sensor minimal). TIDAK membahas kendali optimal LQR dan modern lanjutan (milik Buku 78 (Kontrol Mekatronika dan Robotika)), tidak membahas filter Kalman penuh (di luar cakupan seri ini), dan tidak membahas kendali sistem nonlinier (milik Buku 80 (Kontrol Mekatronika dan Robotika))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: ruang Keadaan: Controllability, Observability, dan Pole Placement untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar estimasi dan estimasi penuh; Bukti, data, dan contoh pendukung estimasi dan estimasi penuh; Penerapan estimasi dan estimasi penuh pada kasus nyata; Sejarah singkat pemahaman tentang estimasi dan estimasi penuh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok estimasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh</li>
    <li>Pokok hubungan dasar estimasi pada subbab ini</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — estimasi; estimasi penuh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, estimasi dan estimasi penuh meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada estimasi dan estimasi penuh, kekeliruan khas pembaca adalah tertukar antara estimasi dan estimasi penuh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai estimasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung estimasi pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — estimasi; estimasi penuh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar estimasi dan estimasi penuh") dan subbab berikutnya ("Penerapan estimasi dan estimasi penuh pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan estimasi dan estimasi penuh pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan estimasi dan estimasi penuh pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai estimasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan estimasi dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — estimasi; estimasi penuh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung estimasi dan estimasi penuh") dan subbab berikutnya ("Sejarah singkat pemahaman tentang estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada estimasi dan estimasi penuh, kekeliruan khas pembaca adalah tertukar antara estimasi dan estimasi penuh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Pada akhir subbab, pembaca sanggup membedakan estimasi dari estimasi penuh dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang estimasi dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti estimasi dan estimasi penuh sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — estimasi; estimasi penuh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur estimasi dan estimasi penuh diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi estimasi dan estimasi penuh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus estimasi dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada estimasi dan estimasi penuh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data estimasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang estimasi dan estimasi penuh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Ruang subbab sebelumnya ("Penerapan estimasi dan estimasi penuh pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan estimasi dan estimasi penuh pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil estimasi dan estimasi penuh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok estimasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai estimasi dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — estimasi; estimasi penuh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh untuk dipakai pada bab berikutnya, "Studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada estimasi dan estimasi penuh dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian observer Luenberger dan pemisahan prinsip dan kedudukannya dalam bab ini; Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah; Penerapan observer Luenberger dan pemisahan prinsip pada kasus nyata; Salah tafsir yang lazim mengenai observer Luenberger dan pemisahan prinsip. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian observer Luenberger dan pemisahan prinsip dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil observer Luenberger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian observer Luenberger dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata</li>
    <li>Pokok pemisahan prinsip pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah observer Luenberger dan pemisahan prinsip, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (observer Luenberger; pemisahan prinsip) diurai lebih dulu, sebab kekeliruan pada studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks observer Luenberger dan pemisahan prinsip.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata yang memuat observer Luenberger: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada observer Luenberger dan pemisahan prinsip baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada observer Luenberger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Ruang subbab berikutnya ("Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, observer Luenberger dan pemisahan prinsip meletakkan bekal bagi seluruh rangkaian studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai observer Luenberger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme observer Luenberger dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata</li>
    <li>Pokok pemisahan prinsip langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah observer Luenberger dan pemisahan prinsip, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — observer Luenberger; pemisahan prinsip — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks observer Luenberger dan pemisahan prinsip.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata yang memuat observer Luenberger: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada observer Luenberger dan pemisahan prinsip baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada observer Luenberger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Ruang subbab sebelumnya ("Pengertian observer Luenberger dan pemisahan prinsip dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan observer Luenberger dan pemisahan prinsip pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian observer Luenberger dan pemisahan prinsip dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan observer Luenberger dan pemisahan prinsip pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada observer Luenberger dan pemisahan prinsip ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan observer Luenberger dan pemisahan prinsip pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai observer Luenberger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan observer Luenberger dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata</li>
    <li>Pokok pemisahan prinsip pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah observer Luenberger dan pemisahan prinsip, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — observer Luenberger; pemisahan prinsip — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks observer Luenberger dan pemisahan prinsip.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata yang memuat observer Luenberger: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada observer Luenberger dan pemisahan prinsip baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada observer Luenberger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai observer Luenberger dan pemisahan prinsip") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai observer Luenberger dan pemisahan prinsip", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada observer Luenberger dan pemisahan prinsip ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai observer Luenberger dan pemisahan prinsip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil observer Luenberger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai observer Luenberger dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata</li>
    <li>Pokok pemisahan prinsip pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah observer Luenberger dan pemisahan prinsip, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (observer Luenberger; pemisahan prinsip) diurai lebih dulu, sebab kekeliruan pada studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks observer Luenberger dan pemisahan prinsip.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata yang memuat observer Luenberger: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada observer Luenberger dan pemisahan prinsip baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada observer Luenberger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Ruang subbab sebelumnya ("Penerapan observer Luenberger dan pemisahan prinsip pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait observer Luenberger dan pemisahan prinsip") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan observer Luenberger dan pemisahan prinsip pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait observer Luenberger dan pemisahan prinsip", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada observer Luenberger dan pemisahan prinsip ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait observer Luenberger dan pemisahan prinsip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan observer Luenberger dari pemisahan prinsip dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait observer Luenberger dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata</li>
    <li>Pokok pemisahan prinsip pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti observer Luenberger dan pemisahan prinsip sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — observer Luenberger; pemisahan prinsip — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur observer Luenberger dan pemisahan prinsip diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi observer Luenberger dan pemisahan prinsip pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus observer Luenberger dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada observer Luenberger dan pemisahan prinsip, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data observer Luenberger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang observer Luenberger dan pemisahan prinsip dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai observer Luenberger dan pemisahan prinsip") dan subbab berikutnya ("Sejarah singkat pemahaman tentang observer Luenberger dan pemisahan prinsip") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai observer Luenberger dan pemisahan prinsip" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang observer Luenberger dan pemisahan prinsip", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil observer Luenberger dan pemisahan prinsip sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang observer Luenberger dan pemisahan prinsip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil observer Luenberger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang observer Luenberger dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata</li>
    <li>Pokok pemisahan prinsip pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: observer Luenberger dan pemisahan prinsip dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — observer Luenberger; pemisahan prinsip — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada observer Luenberger dan pemisahan prinsip bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal observer Luenberger dan pemisahan prinsip dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata diambil kasus yang memuat observer Luenberger, lalu observer Luenberger dan pemisahan prinsip dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data observer Luenberger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga observer Luenberger dan pemisahan prinsip harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait observer Luenberger dan pemisahan prinsip") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait observer Luenberger dan pemisahan prinsip" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata untuk dipakai pada bab berikutnya, "Studi kasus: estimasi dan estimasi penuh pada sistem nyata". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: observer Luenberger dan pemisahan prinsip pada sistem nyata dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Studi kasus: estimasi dan estimasi penuh pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian estimasi dan estimasi penuh dan kedudukannya dalam bab ini; Penerapan estimasi dan estimasi penuh pada kasus nyata; Batas keabsahan dan kegagalan model estimasi dan estimasi penuh; Pertanyaan terbuka terkait estimasi dan estimasi penuh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: estimasi dan estimasi penuh pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian estimasi dan estimasi penuh dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian studi kasus: estimasi dan estimasi penuh pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan estimasi dari estimasi penuh dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian estimasi dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — estimasi; estimasi penuh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: estimasi dan estimasi penuh pada sistem nyata diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: estimasi dan estimasi penuh pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan estimasi dan estimasi penuh pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, estimasi dan estimasi penuh meletakkan bekal bagi seluruh rangkaian studi kasus: estimasi dan estimasi penuh pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan estimasi dan estimasi penuh pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: estimasi dan estimasi penuh pada sistem nyata dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan estimasi dan estimasi penuh pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian studi kasus: estimasi dan estimasi penuh pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil estimasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan estimasi dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata</li>
    <li>Pokok estimasi penuh pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (estimasi; estimasi penuh) diurai lebih dulu, sebab kekeliruan pada studi kasus: estimasi dan estimasi penuh pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: estimasi dan estimasi penuh pada sistem nyata diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata. Ruang subbab sebelumnya ("Pengertian estimasi dan estimasi penuh dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian estimasi dan estimasi penuh dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: estimasi dan estimasi penuh pada sistem nyata dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada estimasi dan estimasi penuh, kekeliruan khas pembaca adalah tertukar antara estimasi dan estimasi penuh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian studi kasus: estimasi dan estimasi penuh pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil estimasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata</li>
    <li>Pokok kegagalan model estimasi pada subbab ini</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — estimasi; estimasi penuh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: estimasi dan estimasi penuh pada sistem nyata diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata. Ruang subbab sebelumnya ("Penerapan estimasi dan estimasi penuh pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan estimasi dan estimasi penuh pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: estimasi dan estimasi penuh pada sistem nyata dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian studi kasus: estimasi dan estimasi penuh pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok estimasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait estimasi dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti estimasi dan estimasi penuh sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — estimasi; estimasi penuh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: estimasi dan estimasi penuh pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur estimasi dan estimasi penuh diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi estimasi dan estimasi penuh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus estimasi dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada estimasi dan estimasi penuh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data estimasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang estimasi dan estimasi penuh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model estimasi dan estimasi penuh") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil estimasi dan estimasi penuh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian studi kasus: estimasi dan estimasi penuh pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan estimasi dari estimasi penuh dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam estimasi dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti estimasi dan estimasi penuh sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (estimasi; estimasi penuh) diurai lebih dulu, sebab kekeliruan pada studi kasus: estimasi dan estimasi penuh pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur estimasi dan estimasi penuh diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi estimasi dan estimasi penuh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus estimasi dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada estimasi dan estimasi penuh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data estimasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang estimasi dan estimasi penuh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: estimasi dan estimasi penuh pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: estimasi dan estimasi penuh pada sistem nyata untuk dipakai pada bab berikutnya, "Pendalaman: regulator otonom dan servo (tracking reference) pengantar". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil estimasi dan estimasi penuh sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pendalaman: regulator otonom dan servo (tracking reference) pengantar</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar; Bukti, data, dan contoh pendukung regulator otonom dan servo (tracking reference) pengantar; Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: regulator otonom dan servo (tracking reference) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pendalaman: regulator otonom dan servo (tracking reference) pengantar. Pada akhir subbab, pembaca sanggup membedakan regulator otonom dari servo (tracking reference) pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian regulator otonom dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, regulator otonom dan servo (tracking reference) pengantar meletakkan bekal bagi seluruh rangkaian pendalaman: regulator otonom dan servo (tracking reference) pengantar. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pendalaman: regulator otonom dan servo (tracking reference) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil regulator otonom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok hubungan dasar regulator otonom pada subbab ini</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: regulator otonom dan servo (tracking reference) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada regulator otonom dan servo (tracking reference) pengantar bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal regulator otonom dan servo (tracking reference) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: regulator otonom dan servo (tracking reference) pengantar diambil kasus yang memuat regulator otonom, lalu regulator otonom dan servo (tracking reference) pengantar dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data regulator otonom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga regulator otonom dan servo (tracking reference) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: regulator otonom dan servo (tracking reference) pengantar dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada regulator otonom dan servo (tracking reference) pengantar, kekeliruan khas pembaca adalah tertukar antara regulator otonom dan servo (tracking reference) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pendalaman: regulator otonom dan servo (tracking reference) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai regulator otonom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung regulator otonom pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti regulator otonom dan servo (tracking reference) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur regulator otonom dan servo (tracking reference) pengantar diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi regulator otonom dan servo (tracking reference) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus regulator otonom dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada regulator otonom dan servo (tracking reference) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data regulator otonom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang regulator otonom dan servo (tracking reference) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil regulator otonom dan servo (tracking reference) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pendalaman: regulator otonom dan servo (tracking reference) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai regulator otonom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan regulator otonom dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada regulator otonom dan servo (tracking reference) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PID menggabungkan koreksi kini, lampau, dan antisipasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pendalaman: regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai regulator otonom dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: regulator otonom dan servo (tracking reference) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — regulator otonom; servo (tracking reference) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada regulator otonom dan servo (tracking reference) pengantar bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal regulator otonom dan servo (tracking reference) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: regulator otonom dan servo (tracking reference) pengantar diambil kasus yang memuat regulator otonom, lalu regulator otonom dan servo (tracking reference) pengantar dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data regulator otonom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga regulator otonom dan servo (tracking reference) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: regulator otonom dan servo (tracking reference) pengantar dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada regulator otonom dan servo (tracking reference) pengantar, kekeliruan khas pembaca adalah tertukar antara regulator otonom dan servo (tracking reference) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pendalaman: regulator otonom dan servo (tracking reference) pengantar. Pada akhir subbab, pembaca sanggup membedakan regulator otonom dari servo (tracking reference) pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang regulator otonom dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (regulator otonom; servo (tracking reference) pengantar) diurai lebih dulu, sebab kekeliruan pada pendalaman: regulator otonom dan servo (tracking reference) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pendalaman: regulator otonom dan servo (tracking reference) pengantar. Pada akhir subbab, pembaca sanggup membedakan regulator otonom dari servo (tracking reference) pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai regulator otonom dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti regulator otonom dan servo (tracking reference) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (regulator otonom; servo (tracking reference) pengantar) diurai lebih dulu, sebab kekeliruan pada pendalaman: regulator otonom dan servo (tracking reference) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur regulator otonom dan servo (tracking reference) pengantar diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi regulator otonom dan servo (tracking reference) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus regulator otonom dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada regulator otonom dan servo (tracking reference) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data regulator otonom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang regulator otonom dan servo (tracking reference) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: regulator otonom dan servo (tracking reference) pengantar untuk dipakai pada bab berikutnya, "Regulator otonom dan servo (tracking reference) pengantar". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil regulator otonom dan servo (tracking reference) pengantar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Regulator otonom dan servo (tracking reference) pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar; Mekanisme regulator otonom dan servo (tracking reference) pengantar langkah demi langkah; Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan regulator otonom dan servo (tracking reference) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian regulator otonom dan servo (tracking reference) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai regulator otonom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian regulator otonom dalam regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti regulator otonom dan servo (tracking reference) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur regulator otonom dan servo (tracking reference) pengantar diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi regulator otonom dan servo (tracking reference) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus regulator otonom dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada regulator otonom dan servo (tracking reference) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data regulator otonom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang regulator otonom dan servo (tracking reference) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, regulator otonom dan servo (tracking reference) pengantar meletakkan bekal bagi seluruh rangkaian regulator otonom dan servo (tracking reference) pengantar. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil regulator otonom dan servo (tracking reference) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok hubungan dasar regulator otonom pada subbab ini</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti regulator otonom dan servo (tracking reference) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur regulator otonom dan servo (tracking reference) pengantar diringkas oleh pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi regulator otonom dan servo (tracking reference) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus regulator otonom dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada regulator otonom dan servo (tracking reference) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data regulator otonom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang regulator otonom dan servo (tracking reference) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme regulator otonom dan servo (tracking reference) pengantar langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme regulator otonom dan servo (tracking reference) pengantar langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil regulator otonom dan servo (tracking reference) pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada regulator otonom dan servo (tracking reference) pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam regulator otonom dan servo (tracking reference) pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme regulator otonom dan servo (tracking reference) pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian regulator otonom dan servo (tracking reference) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil regulator otonom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme regulator otonom dalam regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — regulator otonom; servo (tracking reference) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam regulator otonom dan servo (tracking reference) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada regulator otonom dan servo (tracking reference) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian regulator otonom dan servo (tracking reference) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai regulator otonom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan regulator otonom dalam regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: regulator otonom dan servo (tracking reference) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Unsur istilah yang menyusunnya (regulator otonom; servo (tracking reference) pengantar) diurai lebih dulu, sebab kekeliruan pada regulator otonom dan servo (tracking reference) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada regulator otonom dan servo (tracking reference) pengantar bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal regulator otonom dan servo (tracking reference) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi regulator otonom dan servo (tracking reference) pengantar diambil kasus yang memuat regulator otonom, lalu regulator otonom dan servo (tracking reference) pengantar dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data regulator otonom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga regulator otonom dan servo (tracking reference) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme regulator otonom dan servo (tracking reference) pengantar langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme regulator otonom dan servo (tracking reference) pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan regulator otonom dan servo (tracking reference) pengantar dengan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada regulator otonom dan servo (tracking reference) pengantar, kekeliruan khas pembaca adalah tertukar antara regulator otonom dan servo (tracking reference) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai regulator otonom dalam regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada regulator otonom dan servo (tracking reference) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian regulator otonom dan servo (tracking reference) pengantar. Pada akhir subbab, pembaca sanggup membedakan regulator otonom dari servo (tracking reference) pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam regulator otonom dan servo (tracking reference) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang regulator otonom dalam regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti regulator otonom dan servo (tracking reference) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur regulator otonom dan servo (tracking reference) pengantar diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi regulator otonom dan servo (tracking reference) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus regulator otonom dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada regulator otonom dan servo (tracking reference) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data regulator otonom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang regulator otonom dan servo (tracking reference) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil regulator otonom dan servo (tracking reference) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam regulator otonom dalam regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (regulator otonom; servo (tracking reference) pengantar) diurai lebih dulu, sebab kekeliruan pada regulator otonom dan servo (tracking reference) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal regulator otonom dan servo (tracking reference) pengantar untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian representasi ruang keadaan: controllable dan observable dan kedudukannya dalam bab ini; Mekanisme representasi ruang keadaan: controllable dan observable langkah demi langkah; Bukti, data, dan contoh pendukung representasi ruang keadaan: controllable dan observable; Salah tafsir yang lazim mengenai representasi ruang keadaan: controllable dan observable. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian representasi ruang keadaan: controllable dan observable dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan representasi ruang keadaan: controllable dan observable secara tepat dalam rangkaian besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai representasi ruang keadaan: controllable — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian representasi ruang keadaan: controllable dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable</li>
    <li>Pokok observable pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah representasi ruang keadaan: controllable dan observable, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (representasi ruang keadaan: controllable; observable) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks representasi ruang keadaan: controllable dan observable.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada representasi ruang keadaan: controllable dan observable, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable yang memuat representasi ruang keadaan: controllable: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada representasi ruang keadaan: controllable dan observable baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada representasi ruang keadaan: controllable diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada representasi ruang keadaan: controllable dan observable, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme representasi ruang keadaan: controllable dan observable langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, representasi ruang keadaan: controllable dan observable meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Ke depan, hasilnya diteruskan ke "Mekanisme representasi ruang keadaan: controllable dan observable langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme representasi ruang keadaan: controllable dan observable langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan representasi ruang keadaan: controllable dan observable secara tepat dalam rangkaian besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai representasi ruang keadaan: controllable — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme representasi ruang keadaan: controllable dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable</li>
    <li>Pokok observable langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: representasi ruang keadaan: controllable dan observable dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — representasi ruang keadaan: controllable; observable — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada representasi ruang keadaan: controllable dan observable bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal representasi ruang keadaan: controllable dan observable dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable diambil kasus yang memuat representasi ruang keadaan: controllable, lalu representasi ruang keadaan: controllable dan observable dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data representasi ruang keadaan: controllable dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga representasi ruang keadaan: controllable dan observable harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Ruang subbab sebelumnya ("Pengertian representasi ruang keadaan: controllable dan observable dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung representasi ruang keadaan: controllable dan observable") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian representasi ruang keadaan: controllable dan observable dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, representasi ruang keadaan: controllable dan observable kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung representasi ruang keadaan: controllable dan observable", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada representasi ruang keadaan: controllable dan observable, kekeliruan khas pembaca adalah tertukar antara representasi ruang keadaan: controllable dan observable, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung representasi ruang keadaan: controllable dan observable</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan representasi ruang keadaan: controllable dan observable secara tepat dalam rangkaian besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Pada akhir subbab, pembaca sanggup membedakan representasi ruang keadaan: controllable dari observable dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung representasi ruang keadaan: controllable pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: representasi ruang keadaan: controllable dan observable dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — representasi ruang keadaan: controllable; observable — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada representasi ruang keadaan: controllable dan observable bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal representasi ruang keadaan: controllable dan observable dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable diambil kasus yang memuat representasi ruang keadaan: controllable, lalu representasi ruang keadaan: controllable dan observable dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data representasi ruang keadaan: controllable dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga representasi ruang keadaan: controllable dan observable harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme representasi ruang keadaan: controllable dan observable langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai representasi ruang keadaan: controllable dan observable") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme representasi ruang keadaan: controllable dan observable langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, representasi ruang keadaan: controllable dan observable kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai representasi ruang keadaan: controllable dan observable", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai representasi ruang keadaan: controllable dan observable</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan representasi ruang keadaan: controllable dan observable secara tepat dalam rangkaian besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Pada akhir subbab, pembaca sanggup membedakan representasi ruang keadaan: controllable dari observable dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai representasi ruang keadaan: controllable dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable</li>
    <li>Pokok observable pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: representasi ruang keadaan: controllable dan observable dipahami mengikuti pakem kelompok Teori Sistem Kendali — PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — representasi ruang keadaan: controllable; observable — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada representasi ruang keadaan: controllable dan observable bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal representasi ruang keadaan: controllable dan observable dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable diambil kasus yang memuat representasi ruang keadaan: controllable, lalu representasi ruang keadaan: controllable dan observable dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data representasi ruang keadaan: controllable dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga representasi ruang keadaan: controllable dan observable harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung representasi ruang keadaan: controllable dan observable") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam representasi ruang keadaan: controllable dan observable") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung representasi ruang keadaan: controllable dan observable" sebagai bekal masuk; tanpa bekal itu, representasi ruang keadaan: controllable dan observable kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam representasi ruang keadaan: controllable dan observable", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada representasi ruang keadaan: controllable dan observable, kekeliruan khas pembaca adalah tertukar antara representasi ruang keadaan: controllable dan observable, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam representasi ruang keadaan: controllable dan observable</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan representasi ruang keadaan: controllable dan observable secara tepat dalam rangkaian besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai representasi ruang keadaan: controllable — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam representasi ruang keadaan: controllable dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable</li>
    <li>Pokok observable pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah representasi ruang keadaan: controllable dan observable, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (representasi ruang keadaan: controllable; observable) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks representasi ruang keadaan: controllable dan observable.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada representasi ruang keadaan: controllable dan observable, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable yang memuat representasi ruang keadaan: controllable: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada representasi ruang keadaan: controllable dan observable baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada representasi ruang keadaan: controllable diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada representasi ruang keadaan: controllable dan observable, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai representasi ruang keadaan: controllable dan observable") dan subbab berikutnya ("Sintesis sementara mengenai representasi ruang keadaan: controllable dan observable") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai representasi ruang keadaan: controllable dan observable" sebagai bekal masuk; tanpa bekal itu, representasi ruang keadaan: controllable dan observable kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai representasi ruang keadaan: controllable dan observable", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai representasi ruang keadaan: controllable dan observable</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan representasi ruang keadaan: controllable dan observable secara tepat dalam rangkaian besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok representasi ruang keadaan: controllable tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai representasi ruang keadaan: controllable dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable</li>
    <li>Pokok observable pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: representasi ruang keadaan: controllable dan observable dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — representasi ruang keadaan: controllable; observable — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada representasi ruang keadaan: controllable dan observable bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal representasi ruang keadaan: controllable dan observable dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable diambil kasus yang memuat representasi ruang keadaan: controllable, lalu representasi ruang keadaan: controllable dan observable dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data representasi ruang keadaan: controllable dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga representasi ruang keadaan: controllable dan observable harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam representasi ruang keadaan: controllable dan observable") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam representasi ruang keadaan: controllable dan observable" sebagai bekal masuk; tanpa bekal itu, representasi ruang keadaan: controllable dan observable kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada representasi ruang keadaan: controllable dan observable dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar uji controllability dan observability (kriteria Kalman); Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah; Penerapan uji controllability dan observability (kriteria Kalman) pada kasus nyata; Batas keabsahan dan kegagalan model uji controllability dan observability (kriteria Kalman). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai uji controllability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok hubungan dasar uji controllability pada subbab ini</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: uji controllability dan observability (kriteria Kalman) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — uji controllability; observability (kriteria Kalman) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada uji controllability dan observability (kriteria Kalman) bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal uji controllability dan observability (kriteria Kalman) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) diambil kasus yang memuat uji controllability, lalu uji controllability dan observability (kriteria Kalman) dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data uji controllability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga uji controllability dan observability (kriteria Kalman) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Ruang subbab berikutnya ("Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, uji controllability dan observability (kriteria Kalman) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Ke depan, hasilnya diteruskan ke "Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada uji controllability dan observability (kriteria Kalman), kekeliruan khas pembaca adalah tertukar antara uji controllability dan observability (kriteria Kalman), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai uji controllability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme uji controllability dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji controllability dan observability (kriteria Kalman) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji controllability dan observability (kriteria Kalman) diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji controllability dan observability (kriteria Kalman) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji controllability dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada uji controllability dan observability (kriteria Kalman), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji controllability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji controllability dan observability (kriteria Kalman) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Penerapan uji controllability dan observability (kriteria Kalman) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan uji controllability dan observability (kriteria Kalman) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji controllability dan observability (kriteria Kalman) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada uji controllability dan observability (kriteria Kalman) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan uji controllability dan observability (kriteria Kalman) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan uji controllability dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (uji controllability; observability (kriteria Kalman)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada uji controllability dan observability (kriteria Kalman) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil uji controllability dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok kegagalan model uji controllability pada subbab ini</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Penerapan uji controllability dan observability (kriteria Kalman) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan uji controllability dan observability (kriteria Kalman) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Pada akhir subbab, pembaca sanggup membedakan uji controllability dari observability (kriteria Kalman) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan uji controllability dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji controllability dan observability (kriteria Kalman) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji controllability dan observability (kriteria Kalman) diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji controllability dan observability (kriteria Kalman) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji controllability dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada uji controllability dan observability (kriteria Kalman), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji controllability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji controllability dan observability (kriteria Kalman) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji controllability dan observability (kriteria Kalman) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada uji controllability dan observability (kriteria Kalman) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil uji controllability dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam uji controllability dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Pada akhir subbab, pembaca sanggup membedakan uji controllability dari observability (kriteria Kalman) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai uji controllability dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji controllability dan observability (kriteria Kalman) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji controllability dan observability (kriteria Kalman) diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji controllability dan observability (kriteria Kalman) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji controllability dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada uji controllability dan observability (kriteria Kalman), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji controllability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji controllability dan observability (kriteria Kalman) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang uji controllability dan observability (kriteria Kalman) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji controllability dan observability (kriteria Kalman) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini; Pertanyaan terbuka terkait uji controllability dan observability (kriteria Kalman); Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman); Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian uji controllability dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (uji controllability; observability (kriteria Kalman)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Ruang subbab berikutnya ("Pertanyaan terbuka terkait uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, uji controllability dan observability (kriteria Kalman) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait uji controllability dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: uji controllability dan observability (kriteria Kalman) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada uji controllability dan observability (kriteria Kalman) bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal uji controllability dan observability (kriteria Kalman) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) diambil kasus yang memuat uji controllability, lalu uji controllability dan observability (kriteria Kalman) dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data uji controllability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga uji controllability dan observability (kriteria Kalman) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang uji controllability dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: uji controllability dan observability (kriteria Kalman) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (uji controllability; observability (kriteria Kalman)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada uji controllability dan observability (kriteria Kalman) bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal uji controllability dan observability (kriteria Kalman) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) diambil kasus yang memuat uji controllability, lalu uji controllability dan observability (kriteria Kalman) dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data uji controllability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga uji controllability dan observability (kriteria Kalman) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil uji controllability dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan uji controllability dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: uji controllability dan observability (kriteria Kalman) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — uji controllability; observability (kriteria Kalman) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada uji controllability dan observability (kriteria Kalman) bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal uji controllability dan observability (kriteria Kalman) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) diambil kasus yang memuat uji controllability, lalu uji controllability dan observability (kriteria Kalman) dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data uji controllability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga uji controllability dan observability (kriteria Kalman) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada uji controllability dan observability (kriteria Kalman), kekeliruan khas pembaca adalah tertukar antara uji controllability dan observability (kriteria Kalman), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam uji controllability dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai uji controllability dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada uji controllability dan observability (kriteria Kalman) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar; Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata; Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil regulator otonom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian regulator otonom dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, regulator otonom dan servo (tracking reference) pengantar meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Pada akhir subbab, pembaca sanggup membedakan regulator otonom dari servo (tracking reference) pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok hubungan dasar regulator otonom pada subbab ini</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: regulator otonom dan servo (tracking reference) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada regulator otonom dan servo (tracking reference) pengantar bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal regulator otonom dan servo (tracking reference) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar diambil kasus yang memuat regulator otonom, lalu regulator otonom dan servo (tracking reference) pengantar dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data regulator otonom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga regulator otonom dan servo (tracking reference) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada regulator otonom dan servo (tracking reference) pengantar, kekeliruan khas pembaca adalah tertukar antara regulator otonom dan servo (tracking reference) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai regulator otonom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan regulator otonom dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (regulator otonom; servo (tracking reference) pengantar) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada regulator otonom dan servo (tracking reference) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai regulator otonom dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti regulator otonom dan servo (tracking reference) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Istilah penyusunnya — regulator otonom; servo (tracking reference) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur regulator otonom dan servo (tracking reference) pengantar diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi regulator otonom dan servo (tracking reference) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus regulator otonom dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada regulator otonom dan servo (tracking reference) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data regulator otonom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang regulator otonom dan servo (tracking reference) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil regulator otonom dan servo (tracking reference) pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada regulator otonom dan servo (tracking reference) pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem root locus Evans (1948): jejak kutub saat gain berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil regulator otonom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan regulator otonom dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: regulator otonom dan servo (tracking reference) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada regulator otonom dan servo (tracking reference) pengantar bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal regulator otonom dan servo (tracking reference) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar diambil kasus yang memuat regulator otonom, lalu regulator otonom dan servo (tracking reference) pengantar dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data regulator otonom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga regulator otonom dan servo (tracking reference) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada regulator otonom dan servo (tracking reference) pengantar, kekeliruan khas pembaca adalah tertukar antara regulator otonom dan servo (tracking reference) pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai regulator otonom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam regulator otonom dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: regulator otonom dan servo (tracking reference) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (regulator otonom; servo (tracking reference) pengantar) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada regulator otonom dan servo (tracking reference) pengantar bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal regulator otonom dan servo (tracking reference) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar diambil kasus yang memuat regulator otonom, lalu regulator otonom dan servo (tracking reference) pengantar dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data regulator otonom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga regulator otonom dan servo (tracking reference) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai regulator otonom dalam pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: regulator otonom dan servo (tracking reference) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada regulator otonom dan servo (tracking reference) pengantar bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal regulator otonom dan servo (tracking reference) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar diambil kasus yang memuat regulator otonom, lalu regulator otonom dan servo (tracking reference) pengantar dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data regulator otonom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga regulator otonom dan servo (tracking reference) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar untuk dipakai pada bab berikutnya, "Bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar regulator otonom dan servo (tracking reference) pengantar dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini; Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata; Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar; Pertanyaan terbuka terkait regulator otonom dan servo (tracking reference) pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Pada akhir subbab, pembaca sanggup membedakan regulator otonom dari servo (tracking reference) pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian regulator otonom dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — regulator otonom; servo (tracking reference) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Ruang subbab berikutnya ("Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, regulator otonom dan servo (tracking reference) pengantar meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Ke depan, hasilnya diteruskan ke "Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil regulator otonom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan regulator otonom dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (regulator otonom; servo (tracking reference) pengantar) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian regulator otonom dan servo (tracking reference) pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada regulator otonom dan servo (tracking reference) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai regulator otonom dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah regulator otonom dan servo (tracking reference) pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (regulator otonom; servo (tracking reference) pengantar) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks regulator otonom dan servo (tracking reference) pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar yang memuat regulator otonom: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada regulator otonom dan servo (tracking reference) pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada regulator otonom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada regulator otonom dan servo (tracking reference) pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan regulator otonom dan servo (tracking reference) pengantar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada regulator otonom dan servo (tracking reference) pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait regulator otonom dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti regulator otonom dan servo (tracking reference) pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — regulator otonom; servo (tracking reference) pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur regulator otonom dan servo (tracking reference) pengantar diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi regulator otonom dan servo (tracking reference) pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus regulator otonom dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada regulator otonom dan servo (tracking reference) pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data regulator otonom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang regulator otonom dan servo (tracking reference) pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar") dan subbab berikutnya ("Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil regulator otonom dan servo (tracking reference) pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai regulator otonom dan servo (tracking reference) pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan regulator otonom dan servo (tracking reference) pengantar secara tepat dalam rangkaian bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok regulator otonom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai regulator otonom dalam bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar</li>
    <li>Pokok servo (tracking reference) pengantar pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: regulator otonom dan servo (tracking reference) pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — regulator otonom; servo (tracking reference) pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada regulator otonom dan servo (tracking reference) pengantar bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal regulator otonom dan servo (tracking reference) pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar diambil kasus yang memuat regulator otonom, lalu regulator otonom dan servo (tracking reference) pengantar dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data regulator otonom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga regulator otonom dan servo (tracking reference) pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait regulator otonom dan servo (tracking reference) pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait regulator otonom dan servo (tracking reference) pengantar" sebagai bekal masuk; tanpa bekal itu, regulator otonom dan servo (tracking reference) pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai regulator otonom dan servo (tracking reference) pengantar dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini; Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah; Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman); Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian uji controllability dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji controllability dan observability (kriteria Kalman) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji controllability dan observability (kriteria Kalman) diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji controllability dan observability (kriteria Kalman) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji controllability dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada uji controllability dan observability (kriteria Kalman), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji controllability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji controllability dan observability (kriteria Kalman) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Ruang subbab berikutnya ("Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, uji controllability dan observability (kriteria Kalman) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Ke depan, hasilnya diteruskan ke "Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji controllability dan observability (kriteria Kalman) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai uji controllability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme uji controllability dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji controllability dan observability (kriteria Kalman) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — uji controllability; observability (kriteria Kalman) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji controllability dan observability (kriteria Kalman) diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji controllability dan observability (kriteria Kalman) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji controllability dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada uji controllability dan observability (kriteria Kalman), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji controllability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji controllability dan observability (kriteria Kalman) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji controllability dan observability (kriteria Kalman) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada uji controllability dan observability (kriteria Kalman) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Pada akhir subbab, pembaca sanggup membedakan uji controllability dari observability (kriteria Kalman) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai uji controllability dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: uji controllability dan observability (kriteria Kalman) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (uji controllability; observability (kriteria Kalman)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada uji controllability dan observability (kriteria Kalman) bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal uji controllability dan observability (kriteria Kalman) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman) diambil kasus yang memuat uji controllability, lalu uji controllability dan observability (kriteria Kalman) dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data uji controllability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga uji controllability dan observability (kriteria Kalman) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman) dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada uji controllability dan observability (kriteria Kalman), kekeliruan khas pembaca adalah tertukar antara uji controllability dan observability (kriteria Kalman), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang uji controllability dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (uji controllability; observability (kriteria Kalman)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Pada akhir subbab, pembaca sanggup membedakan uji controllability dari observability (kriteria Kalman) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam uji controllability dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji controllability dan observability (kriteria Kalman) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji controllability dan observability (kriteria Kalman) diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji controllability dan observability (kriteria Kalman) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji controllability dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada uji controllability dan observability (kriteria Kalman), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji controllability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji controllability dan observability (kriteria Kalman) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji controllability dan observability (kriteria Kalman) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Pada akhir subbab, pembaca sanggup membedakan uji controllability dari observability (kriteria Kalman) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai uji controllability dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada uji controllability dan observability (kriteria Kalman) untuk dipakai pada bab berikutnya, "Pendalaman: observer Luenberger dan pemisahan prinsip". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendalaman: observer Luenberger dan pemisahan prinsip</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar observer Luenberger dan pemisahan prinsip; Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah; Batas keabsahan dan kegagalan model observer Luenberger dan pemisahan prinsip; Teknik pengukuran yang terkait dengan observer Luenberger dan pemisahan prinsip. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: observer Luenberger dan pemisahan prinsip sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar observer Luenberger dan pemisahan prinsip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian pendalaman: observer Luenberger dan pemisahan prinsip. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil observer Luenberger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: observer Luenberger dan pemisahan prinsip</li>
    <li>Pokok hubungan dasar observer Luenberger pada subbab ini</li>
    <li>Pokok pemisahan prinsip pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah observer Luenberger dan pemisahan prinsip, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — observer Luenberger; pemisahan prinsip — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: observer Luenberger dan pemisahan prinsip. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks observer Luenberger dan pemisahan prinsip.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: observer Luenberger dan pemisahan prinsip yang memuat observer Luenberger: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada observer Luenberger dan pemisahan prinsip baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada observer Luenberger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: observer Luenberger dan pemisahan prinsip dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, observer Luenberger dan pemisahan prinsip meletakkan bekal bagi seluruh rangkaian pendalaman: observer Luenberger dan pemisahan prinsip. Ke depan, hasilnya diteruskan ke "Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada observer Luenberger dan pemisahan prinsip ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian pendalaman: observer Luenberger dan pemisahan prinsip. Pada akhir subbab, pembaca sanggup membedakan observer Luenberger dari pemisahan prinsip dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: observer Luenberger dan pemisahan prinsip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme observer Luenberger dalam pendalaman: observer Luenberger dan pemisahan prinsip</li>
    <li>Pokok pemisahan prinsip langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah observer Luenberger dan pemisahan prinsip, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — observer Luenberger; pemisahan prinsip — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: observer Luenberger dan pemisahan prinsip, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks observer Luenberger dan pemisahan prinsip.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: observer Luenberger dan pemisahan prinsip yang memuat observer Luenberger: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada observer Luenberger dan pemisahan prinsip baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada observer Luenberger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: observer Luenberger dan pemisahan prinsip. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar observer Luenberger dan pemisahan prinsip") dan subbab berikutnya ("Batas keabsahan dan kegagalan model observer Luenberger dan pemisahan prinsip") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar observer Luenberger dan pemisahan prinsip" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model observer Luenberger dan pemisahan prinsip", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada observer Luenberger dan pemisahan prinsip ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model observer Luenberger dan pemisahan prinsip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian pendalaman: observer Luenberger dan pemisahan prinsip. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil observer Luenberger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: observer Luenberger dan pemisahan prinsip</li>
    <li>Pokok kegagalan model observer Luenberger pada subbab ini</li>
    <li>Pokok pemisahan prinsip pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: observer Luenberger dan pemisahan prinsip dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — observer Luenberger; pemisahan prinsip — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: observer Luenberger dan pemisahan prinsip, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada observer Luenberger dan pemisahan prinsip bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal observer Luenberger dan pemisahan prinsip dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: observer Luenberger dan pemisahan prinsip diambil kasus yang memuat observer Luenberger, lalu observer Luenberger dan pemisahan prinsip dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data observer Luenberger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga observer Luenberger dan pemisahan prinsip harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: observer Luenberger dan pemisahan prinsip. Ruang subbab sebelumnya ("Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan observer Luenberger dan pemisahan prinsip") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme observer Luenberger dan pemisahan prinsip langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan observer Luenberger dan pemisahan prinsip", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: observer Luenberger dan pemisahan prinsip dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan observer Luenberger dan pemisahan prinsip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian pendalaman: observer Luenberger dan pemisahan prinsip. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil observer Luenberger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan observer Luenberger dalam pendalaman: observer Luenberger dan pemisahan prinsip</li>
    <li>Pokok pemisahan prinsip pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah observer Luenberger dan pemisahan prinsip, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — observer Luenberger; pemisahan prinsip — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: observer Luenberger dan pemisahan prinsip. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks observer Luenberger dan pemisahan prinsip.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: observer Luenberger dan pemisahan prinsip yang memuat observer Luenberger: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada observer Luenberger dan pemisahan prinsip baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada observer Luenberger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada observer Luenberger dan pemisahan prinsip, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: observer Luenberger dan pemisahan prinsip. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model observer Luenberger dan pemisahan prinsip") dan subbab berikutnya ("Sintesis sementara mengenai observer Luenberger dan pemisahan prinsip") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model observer Luenberger dan pemisahan prinsip" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai observer Luenberger dan pemisahan prinsip", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada observer Luenberger dan pemisahan prinsip ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai observer Luenberger dan pemisahan prinsip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan observer Luenberger dan pemisahan prinsip secara tepat dalam rangkaian pendalaman: observer Luenberger dan pemisahan prinsip. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai observer Luenberger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai observer Luenberger dalam pendalaman: observer Luenberger dan pemisahan prinsip</li>
    <li>Pokok pemisahan prinsip pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti observer Luenberger dan pemisahan prinsip sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — observer Luenberger; pemisahan prinsip — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: observer Luenberger dan pemisahan prinsip, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur observer Luenberger dan pemisahan prinsip diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi observer Luenberger dan pemisahan prinsip pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus observer Luenberger dari awal sampai akhir: rumusan soal, penerapan pakem galat tunak ditentukan tipe sistem dan bentuk masukan pada observer Luenberger dan pemisahan prinsip, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data observer Luenberger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang observer Luenberger dan pemisahan prinsip dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: observer Luenberger dan pemisahan prinsip. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan observer Luenberger dan pemisahan prinsip") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan observer Luenberger dan pemisahan prinsip" sebagai bekal masuk; tanpa bekal itu, observer Luenberger dan pemisahan prinsip kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: observer Luenberger dan pemisahan prinsip untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil observer Luenberger dan pemisahan prinsip sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini; Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah; Bukti, data, dan contoh pendukung uji controllability dan observability (kriteria Kalman); Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Pada akhir subbab, pembaca sanggup membedakan uji controllability dari observability (kriteria Kalman) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian uji controllability dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — uji controllability; observability (kriteria Kalman) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Ruang subbab berikutnya ("Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, uji controllability dan observability (kriteria Kalman) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Ke depan, hasilnya diteruskan ke "Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Pada akhir subbab, pembaca sanggup membedakan uji controllability dari observability (kriteria Kalman) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme uji controllability dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian uji controllability dan observability (kriteria Kalman) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem root locus Evans (1948): jejak kutub saat gain berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada uji controllability dan observability (kriteria Kalman) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Pada akhir subbab, pembaca sanggup membedakan uji controllability dari observability (kriteria Kalman) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung uji controllability pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji controllability dan observability (kriteria Kalman) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji controllability dan observability (kriteria Kalman) diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji controllability dan observability (kriteria Kalman) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji controllability dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada uji controllability dan observability (kriteria Kalman), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji controllability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji controllability dan observability (kriteria Kalman) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme uji controllability dan observability (kriteria Kalman) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji controllability dan observability (kriteria Kalman) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai uji controllability dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti uji controllability dan observability (kriteria Kalman) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (uji controllability; observability (kriteria Kalman)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur uji controllability dan observability (kriteria Kalman) diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi uji controllability dan observability (kriteria Kalman) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus uji controllability dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada uji controllability dan observability (kriteria Kalman), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data uji controllability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang uji controllability dan observability (kriteria Kalman) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem margin gain dan fasa Bode mengukur kestabilan relatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil uji controllability dan observability (kriteria Kalman) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada uji controllability dan observability (kriteria Kalman) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok uji controllability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan uji controllability dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah uji controllability dan observability (kriteria Kalman), dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — uji controllability; observability (kriteria Kalman) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks uji controllability dan observability (kriteria Kalman).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) yang memuat uji controllability: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada uji controllability dan observability (kriteria Kalman) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada uji controllability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada uji controllability dan observability (kriteria Kalman), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)") dan subbab berikutnya ("Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada uji controllability dan observability (kriteria Kalman) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai uji controllability dan observability (kriteria Kalman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan uji controllability dan observability (kriteria Kalman) secara tepat dalam rangkaian salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai uji controllability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai uji controllability dalam salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman)</li>
    <li>Pokok observability (kriteria Kalman) pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: uji controllability dan observability (kriteria Kalman) dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Pembaca dikenalkan pada kosakata pokoknya — uji controllability; observability (kriteria Kalman) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada uji controllability dan observability (kriteria Kalman) bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal uji controllability dan observability (kriteria Kalman) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) diambil kasus yang memuat uji controllability, lalu uji controllability dan observability (kriteria Kalman) dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data uji controllability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga uji controllability dan observability (kriteria Kalman) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan uji controllability dan observability (kriteria Kalman)" sebagai bekal masuk; tanpa bekal itu, uji controllability dan observability (kriteria Kalman) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) untuk dipakai pada bab berikutnya, "Mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang uji controllability dan observability (kriteria Kalman) dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian state transition matrix dan penyelesaian persamaan keadaan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar state transition matrix dan penyelesaian persamaan keadaan; Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah; Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian state transition matrix dan penyelesaian persamaan keadaan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok state transition matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian state transition matrix dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: state transition matrix dan penyelesaian persamaan keadaan dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — state transition matrix; penyelesaian persamaan keadaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada state transition matrix dan penyelesaian persamaan keadaan bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal state transition matrix dan penyelesaian persamaan keadaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan diambil kasus yang memuat state transition matrix, lalu state transition matrix dan penyelesaian persamaan keadaan dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data state transition matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga state transition matrix dan penyelesaian persamaan keadaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, state transition matrix dan penyelesaian persamaan keadaan meletakkan bekal bagi seluruh rangkaian mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar state transition matrix dan penyelesaian persamaan keadaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada state transition matrix dan penyelesaian persamaan keadaan, kekeliruan khas pembaca adalah tertukar antara state transition matrix dan penyelesaian persamaan keadaan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar state transition matrix dan penyelesaian persamaan keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai state transition matrix — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok hubungan dasar state transition matrix pada subbab ini</li>
    <li>Pokok penyelesaian persamaan keadaan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: state transition matrix dan penyelesaian persamaan keadaan dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — state transition matrix; penyelesaian persamaan keadaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada state transition matrix dan penyelesaian persamaan keadaan bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal state transition matrix dan penyelesaian persamaan keadaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan diambil kasus yang memuat state transition matrix, lalu state transition matrix dan penyelesaian persamaan keadaan dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data state transition matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga state transition matrix dan penyelesaian persamaan keadaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian state transition matrix dan penyelesaian persamaan keadaan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian state transition matrix dan penyelesaian persamaan keadaan dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada state transition matrix dan penyelesaian persamaan keadaan, kekeliruan khas pembaca adalah tertukar antara state transition matrix dan penyelesaian persamaan keadaan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok state transition matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme state transition matrix dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah state transition matrix dan penyelesaian persamaan keadaan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PID menggabungkan koreksi kini, lampau, dan antisipasi. Pembaca dikenalkan pada kosakata pokoknya — state transition matrix; penyelesaian persamaan keadaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks state transition matrix dan penyelesaian persamaan keadaan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada state transition matrix dan penyelesaian persamaan keadaan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan yang memuat state transition matrix: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada state transition matrix dan penyelesaian persamaan keadaan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada state transition matrix diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada state transition matrix dan penyelesaian persamaan keadaan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar state transition matrix dan penyelesaian persamaan keadaan") dan subbab berikutnya ("Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar state transition matrix dan penyelesaian persamaan keadaan" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem galat tunak ditentukan tipe sistem dan bentuk masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada state transition matrix dan penyelesaian persamaan keadaan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok state transition matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan state transition matrix dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti state transition matrix dan penyelesaian persamaan keadaan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — state transition matrix; penyelesaian persamaan keadaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur state transition matrix dan penyelesaian persamaan keadaan diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi state transition matrix dan penyelesaian persamaan keadaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus state transition matrix dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada state transition matrix dan penyelesaian persamaan keadaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data state transition matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang state transition matrix dan penyelesaian persamaan keadaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model state transition matrix dan penyelesaian persamaan keadaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil state transition matrix dan penyelesaian persamaan keadaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada state transition matrix dan penyelesaian persamaan keadaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model state transition matrix dan penyelesaian persamaan keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai state transition matrix — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok kegagalan model state transition matrix pada subbab ini</li>
    <li>Pokok penyelesaian persamaan keadaan pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: state transition matrix dan penyelesaian persamaan keadaan dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — state transition matrix; penyelesaian persamaan keadaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada state transition matrix dan penyelesaian persamaan keadaan bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal state transition matrix dan penyelesaian persamaan keadaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan diambil kasus yang memuat state transition matrix, lalu state transition matrix dan penyelesaian persamaan keadaan dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data state transition matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga state transition matrix dan penyelesaian persamaan keadaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Ruang subbab sebelumnya ("Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait state transition matrix dan penyelesaian persamaan keadaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada state transition matrix dan penyelesaian persamaan keadaan, kekeliruan khas pembaca adalah tertukar antara state transition matrix dan penyelesaian persamaan keadaan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait state transition matrix dan penyelesaian persamaan keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok state transition matrix tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait state transition matrix dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah state transition matrix dan penyelesaian persamaan keadaan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Unsur istilah yang menyusunnya (state transition matrix; penyelesaian persamaan keadaan) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks state transition matrix dan penyelesaian persamaan keadaan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada state transition matrix dan penyelesaian persamaan keadaan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan yang memuat state transition matrix: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada state transition matrix dan penyelesaian persamaan keadaan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada state transition matrix diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada state transition matrix dan penyelesaian persamaan keadaan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model state transition matrix dan penyelesaian persamaan keadaan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model state transition matrix dan penyelesaian persamaan keadaan" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan state transition matrix dan penyelesaian persamaan keadaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada state transition matrix dan penyelesaian persamaan keadaan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan state transition matrix dan penyelesaian persamaan keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Pada akhir subbab, pembaca sanggup membedakan state transition matrix dari penyelesaian persamaan keadaan dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan state transition matrix dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah state transition matrix dan penyelesaian persamaan keadaan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (state transition matrix; penyelesaian persamaan keadaan) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks state transition matrix dan penyelesaian persamaan keadaan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada state transition matrix dan penyelesaian persamaan keadaan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan yang memuat state transition matrix: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada state transition matrix dan penyelesaian persamaan keadaan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada state transition matrix diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada state transition matrix dan penyelesaian persamaan keadaan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait state transition matrix dan penyelesaian persamaan keadaan" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik state transition matrix dan penyelesaian persamaan keadaan untuk dipakai pada bab berikutnya, "Mekanisme di balik keterbatasan pengukuran (sensor minimal)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada state transition matrix dan penyelesaian persamaan keadaan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Mekanisme di balik keterbatasan pengukuran (sensor minimal)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme keterbatasan pengukuran (sensor minimal) langkah demi langkah; Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal); Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal); Teknik pengukuran yang terkait dengan keterbatasan pengukuran (sensor minimal). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik keterbatasan pengukuran (sensor minimal) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme keterbatasan pengukuran (sensor minimal) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian mekanisme di balik keterbatasan pengukuran (sensor minimal). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok keterbatasan pengukuran (sensor minimal) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme keterbatasan pengukuran (sensor minimal) langkah demi langkah dalam mekanisme di balik keterbatasan pengukuran (sensor minimal)</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah keterbatasan pengukuran (sensor minimal), dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (keterbatasan pengukuran (sensor minimal)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik keterbatasan pengukuran (sensor minimal) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks keterbatasan pengukuran (sensor minimal).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik keterbatasan pengukuran (sensor minimal) yang memuat keterbatasan pengukuran (sensor minimal): diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama diterapkan pada keterbatasan pengukuran (sensor minimal) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada keterbatasan pengukuran (sensor minimal) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik keterbatasan pengukuran (sensor minimal). Ruang subbab berikutnya ("Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, keterbatasan pengukuran (sensor minimal) meletakkan bekal bagi seluruh rangkaian mekanisme di balik keterbatasan pengukuran (sensor minimal). Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada keterbatasan pengukuran (sensor minimal) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (margin gain dan fasa Bode mengukur kestabilan relatif); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian mekanisme di balik keterbatasan pengukuran (sensor minimal). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok keterbatasan pengukuran (sensor minimal) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal) dalam mekanisme di balik keterbatasan pengukuran (sensor minimal)</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: keterbatasan pengukuran (sensor minimal) dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — keterbatasan pengukuran (sensor minimal) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik keterbatasan pengukuran (sensor minimal), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada keterbatasan pengukuran (sensor minimal) bertumpu pada pakem kelompok ini: galat tunak ditentukan tipe sistem dan bentuk masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal keterbatasan pengukuran (sensor minimal) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik keterbatasan pengukuran (sensor minimal) diambil kasus yang memuat keterbatasan pengukuran (sensor minimal), lalu keterbatasan pengukuran (sensor minimal) dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data keterbatasan pengukuran (sensor minimal) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga keterbatasan pengukuran (sensor minimal) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik keterbatasan pengukuran (sensor minimal) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme keterbatasan pengukuran (sensor minimal) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme keterbatasan pengukuran (sensor minimal) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik keterbatasan pengukuran (sensor minimal) dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian mekanisme di balik keterbatasan pengukuran (sensor minimal). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok keterbatasan pengukuran (sensor minimal) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal) dalam mekanisme di balik keterbatasan pengukuran (sensor minimal)</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah keterbatasan pengukuran (sensor minimal), dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — keterbatasan pengukuran (sensor minimal) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik keterbatasan pengukuran (sensor minimal). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks keterbatasan pengukuran (sensor minimal).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik keterbatasan pengukuran (sensor minimal) yang memuat keterbatasan pengukuran (sensor minimal): diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada keterbatasan pengukuran (sensor minimal) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada keterbatasan pengukuran (sensor minimal) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik keterbatasan pengukuran (sensor minimal). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian mekanisme di balik keterbatasan pengukuran (sensor minimal). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai keterbatasan pengukuran (sensor minimal) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan keterbatasan pengukuran (sensor minimal) dalam mekanisme di balik keterbatasan pengukuran (sensor minimal)</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah keterbatasan pengukuran (sensor minimal), dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — keterbatasan pengukuran (sensor minimal) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik keterbatasan pengukuran (sensor minimal). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks keterbatasan pengukuran (sensor minimal).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik keterbatasan pengukuran (sensor minimal) yang memuat keterbatasan pengukuran (sensor minimal): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada keterbatasan pengukuran (sensor minimal) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada keterbatasan pengukuran (sensor minimal) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik keterbatasan pengukuran (sensor minimal). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)") dan subbab berikutnya ("Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada keterbatasan pengukuran (sensor minimal) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (galat tunak ditentukan tipe sistem dan bentuk masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian mekanisme di balik keterbatasan pengukuran (sensor minimal). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai keterbatasan pengukuran (sensor minimal) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai keterbatasan pengukuran (sensor minimal) dalam mekanisme di balik keterbatasan pengukuran (sensor minimal)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti keterbatasan pengukuran (sensor minimal) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — keterbatasan pengukuran (sensor minimal) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik keterbatasan pengukuran (sensor minimal). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur keterbatasan pengukuran (sensor minimal) diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi keterbatasan pengukuran (sensor minimal) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus keterbatasan pengukuran (sensor minimal) dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada keterbatasan pengukuran (sensor minimal), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data keterbatasan pengukuran (sensor minimal) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang keterbatasan pengukuran (sensor minimal) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik keterbatasan pengukuran (sensor minimal). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik keterbatasan pengukuran (sensor minimal) untuk dipakai pada bab berikutnya, "Teknik analisis terkait estimasi dan estimasi penuh". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil keterbatasan pengukuran (sensor minimal) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teknik analisis terkait estimasi dan estimasi penuh</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian estimasi dan estimasi penuh dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung estimasi dan estimasi penuh; Penerapan estimasi dan estimasi penuh pada kasus nyata; Pertanyaan terbuka terkait estimasi dan estimasi penuh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait estimasi dan estimasi penuh sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian estimasi dan estimasi penuh dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian teknik analisis terkait estimasi dan estimasi penuh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai estimasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian estimasi dalam teknik analisis terkait estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — estimasi; estimasi penuh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait estimasi dan estimasi penuh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait estimasi dan estimasi penuh diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait estimasi dan estimasi penuh dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, estimasi dan estimasi penuh meletakkan bekal bagi seluruh rangkaian teknik analisis terkait estimasi dan estimasi penuh. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait estimasi dan estimasi penuh dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian teknik analisis terkait estimasi dan estimasi penuh. Pada akhir subbab, pembaca sanggup membedakan estimasi dari estimasi penuh dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait estimasi dan estimasi penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait estimasi dan estimasi penuh</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung estimasi pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah estimasi dan estimasi penuh, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — estimasi; estimasi penuh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait estimasi dan estimasi penuh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks estimasi dan estimasi penuh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada estimasi dan estimasi penuh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait estimasi dan estimasi penuh yang memuat estimasi: diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada estimasi dan estimasi penuh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada estimasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada estimasi dan estimasi penuh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait estimasi dan estimasi penuh. Ruang subbab sebelumnya ("Pengertian estimasi dan estimasi penuh dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan estimasi dan estimasi penuh pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian estimasi dan estimasi penuh dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan estimasi dan estimasi penuh pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan estimasi dan estimasi penuh pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian teknik analisis terkait estimasi dan estimasi penuh. Pada akhir subbab, pembaca sanggup membedakan estimasi dari estimasi penuh dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait estimasi dan estimasi penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan estimasi dalam teknik analisis terkait estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada kasus nyata pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah estimasi dan estimasi penuh, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (estimasi; estimasi penuh) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait estimasi dan estimasi penuh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks estimasi dan estimasi penuh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada estimasi dan estimasi penuh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait estimasi dan estimasi penuh yang memuat estimasi: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada estimasi dan estimasi penuh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada estimasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada estimasi dan estimasi penuh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait estimasi dan estimasi penuh. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung estimasi dan estimasi penuh") dan subbab berikutnya ("Pertanyaan terbuka terkait estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada estimasi dan estimasi penuh ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (root locus Evans (1948): jejak kutub saat gain berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian teknik analisis terkait estimasi dan estimasi penuh. Pada akhir subbab, pembaca sanggup membedakan estimasi dari estimasi penuh dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait estimasi dan estimasi penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait estimasi dalam teknik analisis terkait estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah estimasi dan estimasi penuh, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — estimasi; estimasi penuh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait estimasi dan estimasi penuh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks estimasi dan estimasi penuh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada estimasi dan estimasi penuh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait estimasi dan estimasi penuh yang memuat estimasi: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada estimasi dan estimasi penuh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada estimasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada estimasi dan estimasi penuh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait estimasi dan estimasi penuh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan estimasi dan estimasi penuh pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan estimasi dan estimasi penuh pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian teknik analisis terkait estimasi dan estimasi penuh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai estimasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang estimasi dalam teknik analisis terkait estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah estimasi dan estimasi penuh, dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Istilah penyusunnya — estimasi; estimasi penuh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait estimasi dan estimasi penuh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks estimasi dan estimasi penuh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada estimasi dan estimasi penuh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait estimasi dan estimasi penuh yang memuat estimasi: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada estimasi dan estimasi penuh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada estimasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada estimasi dan estimasi penuh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait estimasi dan estimasi penuh. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait estimasi dan estimasi penuh") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian teknik analisis terkait estimasi dan estimasi penuh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai estimasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan estimasi dalam teknik analisis terkait estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah estimasi dan estimasi penuh, dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — estimasi; estimasi penuh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait estimasi dan estimasi penuh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks estimasi dan estimasi penuh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada estimasi dan estimasi penuh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait estimasi dan estimasi penuh yang memuat estimasi: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada estimasi dan estimasi penuh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada estimasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada estimasi dan estimasi penuh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait estimasi dan estimasi penuh. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang estimasi dan estimasi penuh") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam estimasi dan estimasi penuh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada estimasi dan estimasi penuh ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam estimasi dan estimasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan estimasi dan estimasi penuh secara tepat dalam rangkaian teknik analisis terkait estimasi dan estimasi penuh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil estimasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam estimasi dalam teknik analisis terkait estimasi dan estimasi penuh</li>
    <li>Pokok estimasi penuh pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: estimasi dan estimasi penuh dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Istilah penyusunnya — estimasi; estimasi penuh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait estimasi dan estimasi penuh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada estimasi dan estimasi penuh bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal estimasi dan estimasi penuh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait estimasi dan estimasi penuh diambil kasus yang memuat estimasi, lalu estimasi dan estimasi penuh dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data estimasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga estimasi dan estimasi penuh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait estimasi dan estimasi penuh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan estimasi dan estimasi penuh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan estimasi dan estimasi penuh" sebagai bekal masuk; tanpa bekal itu, estimasi dan estimasi penuh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait estimasi dan estimasi penuh untuk dipakai pada bab berikutnya, "State transition matrix dan penyelesaian persamaan keadaan". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait estimasi dan estimasi penuh dengan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: State transition matrix dan penyelesaian persamaan keadaan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah; Bukti, data, dan contoh pendukung state transition matrix dan penyelesaian persamaan keadaan; Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata; Salah tafsir yang lazim mengenai state transition matrix dan penyelesaian persamaan keadaan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan state transition matrix dan penyelesaian persamaan keadaan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian state transition matrix dan penyelesaian persamaan keadaan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai state transition matrix — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme state transition matrix dalam state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: state transition matrix dan penyelesaian persamaan keadaan dipahami mengikuti pakem kelompok Teori Sistem Kendali — root locus Evans (1948): jejak kutub saat gain berubah. Unsur istilah yang menyusunnya (state transition matrix; penyelesaian persamaan keadaan) diurai lebih dulu, sebab kekeliruan pada state transition matrix dan penyelesaian persamaan keadaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada state transition matrix dan penyelesaian persamaan keadaan bertumpu pada pakem kelompok ini: PID menggabungkan koreksi kini, lampau, dan antisipasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal state transition matrix dan penyelesaian persamaan keadaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi state transition matrix dan penyelesaian persamaan keadaan diambil kasus yang memuat state transition matrix, lalu state transition matrix dan penyelesaian persamaan keadaan dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data state transition matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga state transition matrix dan penyelesaian persamaan keadaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini state transition matrix dan penyelesaian persamaan keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, state transition matrix dan penyelesaian persamaan keadaan meletakkan bekal bagi seluruh rangkaian state transition matrix dan penyelesaian persamaan keadaan. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung state transition matrix dan penyelesaian persamaan keadaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan state transition matrix dan penyelesaian persamaan keadaan dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada state transition matrix dan penyelesaian persamaan keadaan, kekeliruan khas pembaca adalah tertukar antara state transition matrix dan penyelesaian persamaan keadaan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung state transition matrix dan penyelesaian persamaan keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian state transition matrix dan penyelesaian persamaan keadaan. Pada akhir subbab, pembaca sanggup membedakan state transition matrix dari penyelesaian persamaan keadaan dan memilih pendekatan yang tepat untuk masing-masing di dalam state transition matrix dan penyelesaian persamaan keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung state transition matrix pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: state transition matrix dan penyelesaian persamaan keadaan dipahami mengikuti pakem kelompok Teori Sistem Kendali — PID menggabungkan koreksi kini, lampau, dan antisipasi. Unsur istilah yang menyusunnya (state transition matrix; penyelesaian persamaan keadaan) diurai lebih dulu, sebab kekeliruan pada state transition matrix dan penyelesaian persamaan keadaan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada state transition matrix dan penyelesaian persamaan keadaan bertumpu pada pakem kelompok ini: root locus Evans (1948): jejak kutub saat gain berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal state transition matrix dan penyelesaian persamaan keadaan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi state transition matrix dan penyelesaian persamaan keadaan diambil kasus yang memuat state transition matrix, lalu state transition matrix dan penyelesaian persamaan keadaan dikerjakan mengikuti pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data state transition matrix dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga state transition matrix dan penyelesaian persamaan keadaan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam state transition matrix dan penyelesaian persamaan keadaan. Ruang subbab sebelumnya ("Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah") dan subbab berikutnya ("Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme state transition matrix dan penyelesaian persamaan keadaan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan state transition matrix dan penyelesaian persamaan keadaan dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada state transition matrix dan penyelesaian persamaan keadaan, kekeliruan khas pembaca adalah tertukar antara state transition matrix dan penyelesaian persamaan keadaan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian state transition matrix dan penyelesaian persamaan keadaan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai state transition matrix — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan state transition matrix dalam state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti state transition matrix dan penyelesaian persamaan keadaan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — state transition matrix; penyelesaian persamaan keadaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di state transition matrix dan penyelesaian persamaan keadaan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur state transition matrix dan penyelesaian persamaan keadaan diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi state transition matrix dan penyelesaian persamaan keadaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus state transition matrix dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada state transition matrix dan penyelesaian persamaan keadaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data state transition matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang state transition matrix dan penyelesaian persamaan keadaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam state transition matrix dan penyelesaian persamaan keadaan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung state transition matrix dan penyelesaian persamaan keadaan") dan subbab berikutnya ("Salah tafsir yang lazim mengenai state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung state transition matrix dan penyelesaian persamaan keadaan" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai state transition matrix dan penyelesaian persamaan keadaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil state transition matrix dan penyelesaian persamaan keadaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada state transition matrix dan penyelesaian persamaan keadaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam state transition matrix dan penyelesaian persamaan keadaan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai state transition matrix dan penyelesaian persamaan keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian state transition matrix dan penyelesaian persamaan keadaan. Pada akhir subbab, pembaca sanggup membedakan state transition matrix dari penyelesaian persamaan keadaan dan memilih pendekatan yang tepat untuk masing-masing di dalam state transition matrix dan penyelesaian persamaan keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai state transition matrix dalam state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah state transition matrix dan penyelesaian persamaan keadaan, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — state transition matrix; penyelesaian persamaan keadaan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam state transition matrix dan penyelesaian persamaan keadaan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks state transition matrix dan penyelesaian persamaan keadaan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada state transition matrix dan penyelesaian persamaan keadaan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang state transition matrix dan penyelesaian persamaan keadaan yang memuat state transition matrix: diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada state transition matrix dan penyelesaian persamaan keadaan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada state transition matrix diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada state transition matrix dan penyelesaian persamaan keadaan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam state transition matrix dan penyelesaian persamaan keadaan. Ruang subbab sebelumnya ("Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan state transition matrix dan penyelesaian persamaan keadaan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai state transition matrix dan penyelesaian persamaan keadaan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada state transition matrix dan penyelesaian persamaan keadaan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer: rasio Laplace keluaran terhadap masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai state transition matrix dan penyelesaian persamaan keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan state transition matrix dan penyelesaian persamaan keadaan secara tepat dalam rangkaian state transition matrix dan penyelesaian persamaan keadaan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai state transition matrix — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai state transition matrix dalam state transition matrix dan penyelesaian persamaan keadaan</li>
    <li>Pokok penyelesaian persamaan keadaan pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti state transition matrix dan penyelesaian persamaan keadaan sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — state transition matrix; penyelesaian persamaan keadaan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di state transition matrix dan penyelesaian persamaan keadaan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur state transition matrix dan penyelesaian persamaan keadaan diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi state transition matrix dan penyelesaian persamaan keadaan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus state transition matrix dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada state transition matrix dan penyelesaian persamaan keadaan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data state transition matrix yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang state transition matrix dan penyelesaian persamaan keadaan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini state transition matrix dan penyelesaian persamaan keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai state transition matrix dan penyelesaian persamaan keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai state transition matrix dan penyelesaian persamaan keadaan" sebagai bekal masuk; tanpa bekal itu, state transition matrix dan penyelesaian persamaan keadaan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal state transition matrix dan penyelesaian persamaan keadaan untuk dipakai pada bab berikutnya, "Keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil state transition matrix dan penyelesaian persamaan keadaan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada state transition matrix dan penyelesaian persamaan keadaan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam state transition matrix dan penyelesaian persamaan keadaan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian keterbatasan pengukuran (sensor minimal) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal); Penerapan keterbatasan pengukuran (sensor minimal) pada kasus nyata; Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian keterbatasan pengukuran (sensor minimal) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai keterbatasan pengukuran (sensor minimal) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian keterbatasan pengukuran (sensor minimal) dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah keterbatasan pengukuran (sensor minimal), dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Istilah penyusunnya — keterbatasan pengukuran (sensor minimal) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks keterbatasan pengukuran (sensor minimal).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini yang memuat keterbatasan pengukuran (sensor minimal): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer: rasio Laplace keluaran terhadap masukan diterapkan pada keterbatasan pengukuran (sensor minimal) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada keterbatasan pengukuran (sensor minimal) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, keterbatasan pengukuran (sensor minimal) meletakkan bekal bagi seluruh rangkaian keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai keterbatasan pengukuran (sensor minimal) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung keterbatasan pengukuran (sensor minimal) pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti keterbatasan pengukuran (sensor minimal) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — keterbatasan pengukuran (sensor minimal) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur keterbatasan pengukuran (sensor minimal) diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi keterbatasan pengukuran (sensor minimal) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus keterbatasan pengukuran (sensor minimal) dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada keterbatasan pengukuran (sensor minimal), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data keterbatasan pengukuran (sensor minimal) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang keterbatasan pengukuran (sensor minimal) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian keterbatasan pengukuran (sensor minimal) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan keterbatasan pengukuran (sensor minimal) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian keterbatasan pengukuran (sensor minimal) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan keterbatasan pengukuran (sensor minimal) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil keterbatasan pengukuran (sensor minimal) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan keterbatasan pengukuran (sensor minimal) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil keterbatasan pengukuran (sensor minimal) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan keterbatasan pengukuran (sensor minimal) pada kasus nyata dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah keterbatasan pengukuran (sensor minimal), dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (keterbatasan pengukuran (sensor minimal)) diurai lebih dulu, sebab kekeliruan pada keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks keterbatasan pengukuran (sensor minimal).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini yang memuat keterbatasan pengukuran (sensor minimal): diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada keterbatasan pengukuran (sensor minimal) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada keterbatasan pengukuran (sensor minimal) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada keterbatasan pengukuran (sensor minimal) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai keterbatasan pengukuran (sensor minimal) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model keterbatasan pengukuran (sensor minimal) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah keterbatasan pengukuran (sensor minimal), dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — keterbatasan pengukuran (sensor minimal) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks keterbatasan pengukuran (sensor minimal).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini yang memuat keterbatasan pengukuran (sensor minimal): diketahui dan ditanyakan ditulis lebih dulu, pakem margin gain dan fasa Bode mengukur kestabilan relatif diterapkan pada keterbatasan pengukuran (sensor minimal) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada keterbatasan pengukuran (sensor minimal) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan keterbatasan pengukuran (sensor minimal) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan keterbatasan pengukuran (sensor minimal) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok keterbatasan pengukuran (sensor minimal) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal) dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti keterbatasan pengukuran (sensor minimal) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — keterbatasan pengukuran (sensor minimal) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur keterbatasan pengukuran (sensor minimal) diringkas oleh pakem kelompok berikut: root locus Evans (1948): jejak kutub saat gain berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi keterbatasan pengukuran (sensor minimal) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus keterbatasan pengukuran (sensor minimal) dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada keterbatasan pengukuran (sensor minimal), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data keterbatasan pengukuran (sensor minimal) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang keterbatasan pengukuran (sensor minimal) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)") dan subbab berikutnya ("Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil keterbatasan pengukuran (sensor minimal) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai keterbatasan pengukuran (sensor minimal) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai keterbatasan pengukuran (sensor minimal) dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti keterbatasan pengukuran (sensor minimal) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Pembaca dikenalkan pada kosakata pokoknya — keterbatasan pengukuran (sensor minimal) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur keterbatasan pengukuran (sensor minimal) diringkas oleh pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi keterbatasan pengukuran (sensor minimal) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus keterbatasan pengukuran (sensor minimal) dari awal sampai akhir: rumusan soal, penerapan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n pada keterbatasan pengukuran (sensor minimal), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data keterbatasan pengukuran (sensor minimal) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang keterbatasan pengukuran (sensor minimal) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan keterbatasan pengukuran (sensor minimal) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Model teoretis untuk dekomposisi Kalman pengantar". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil keterbatasan pengukuran (sensor minimal) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Model teoretis untuk dekomposisi Kalman pengantar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian dekomposisi Kalman pengantar dan kedudukannya dalam bab ini; Mekanisme dekomposisi Kalman pengantar langkah demi langkah; Bukti, data, dan contoh pendukung dekomposisi Kalman pengantar; Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk dekomposisi Kalman pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian dekomposisi Kalman pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian model teoretis untuk dekomposisi Kalman pengantar. Pada akhir subbab, pembaca sanggup membedakan dekomposisi Kalman pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk dekomposisi Kalman pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian dekomposisi Kalman pengantar dalam model teoretis untuk dekomposisi Kalman pengantar</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dekomposisi Kalman pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk dekomposisi Kalman pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dekomposisi Kalman pengantar diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dekomposisi Kalman pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dekomposisi Kalman pengantar dari awal sampai akhir: rumusan soal, penerapan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi pada dekomposisi Kalman pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dekomposisi Kalman pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dekomposisi Kalman pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk dekomposisi Kalman pengantar. Ruang subbab berikutnya ("Mekanisme dekomposisi Kalman pengantar langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dekomposisi Kalman pengantar meletakkan bekal bagi seluruh rangkaian model teoretis untuk dekomposisi Kalman pengantar. Ke depan, hasilnya diteruskan ke "Mekanisme dekomposisi Kalman pengantar langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dekomposisi Kalman pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme dekomposisi Kalman pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian model teoretis untuk dekomposisi Kalman pengantar. Pada akhir subbab, pembaca sanggup membedakan dekomposisi Kalman pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk dekomposisi Kalman pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme dekomposisi Kalman pengantar langkah demi langkah dalam model teoretis untuk dekomposisi Kalman pengantar</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dekomposisi Kalman pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk dekomposisi Kalman pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dekomposisi Kalman pengantar diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dekomposisi Kalman pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dekomposisi Kalman pengantar dari awal sampai akhir: rumusan soal, penerapan pakem margin gain dan fasa Bode mengukur kestabilan relatif pada dekomposisi Kalman pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dekomposisi Kalman pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dekomposisi Kalman pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk dekomposisi Kalman pengantar. Ruang subbab sebelumnya ("Pengertian dekomposisi Kalman pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian dekomposisi Kalman pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dekomposisi Kalman pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada dekomposisi Kalman pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk dekomposisi Kalman pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian model teoretis untuk dekomposisi Kalman pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dekomposisi Kalman pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk dekomposisi Kalman pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung dekomposisi Kalman pengantar pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dekomposisi Kalman pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — dekomposisi Kalman pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk dekomposisi Kalman pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dekomposisi Kalman pengantar diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dekomposisi Kalman pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dekomposisi Kalman pengantar dari awal sampai akhir: rumusan soal, penerapan pakem root locus Evans (1948): jejak kutub saat gain berubah pada dekomposisi Kalman pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dekomposisi Kalman pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dekomposisi Kalman pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk dekomposisi Kalman pengantar. Ruang subbab sebelumnya ("Mekanisme dekomposisi Kalman pengantar langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme dekomposisi Kalman pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dekomposisi Kalman pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian model teoretis untuk dekomposisi Kalman pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dekomposisi Kalman pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk dekomposisi Kalman pengantar</li>
    <li>Pokok kegagalan model dekomposisi Kalman pengantar pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dekomposisi Kalman pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — dekomposisi Kalman pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk dekomposisi Kalman pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer: rasio Laplace keluaran terhadap masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dekomposisi Kalman pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dekomposisi Kalman pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk dekomposisi Kalman pengantar yang memuat dekomposisi Kalman pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem PID menggabungkan koreksi kini, lampau, dan antisipasi diterapkan pada dekomposisi Kalman pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dekomposisi Kalman pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dekomposisi Kalman pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk dekomposisi Kalman pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung dekomposisi Kalman pengantar") dan subbab berikutnya ("Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian model teoretis untuk dekomposisi Kalman pengantar. Pada akhir subbab, pembaca sanggup membedakan dekomposisi Kalman pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk dekomposisi Kalman pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai dekomposisi Kalman pengantar dalam model teoretis untuk dekomposisi Kalman pengantar</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dekomposisi Kalman pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk dekomposisi Kalman pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dekomposisi Kalman pengantar diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dekomposisi Kalman pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dekomposisi Kalman pengantar dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada dekomposisi Kalman pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dekomposisi Kalman pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dekomposisi Kalman pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk dekomposisi Kalman pengantar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dekomposisi Kalman pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada dekomposisi Kalman pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk dekomposisi Kalman pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem margin gain dan fasa Bode mengukur kestabilan relatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian model teoretis untuk dekomposisi Kalman pengantar. Pada akhir subbab, pembaca sanggup membedakan dekomposisi Kalman pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk dekomposisi Kalman pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar dalam model teoretis untuk dekomposisi Kalman pengantar</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dekomposisi Kalman pengantar, dibaca persis dalam pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — dekomposisi Kalman pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk dekomposisi Kalman pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dekomposisi Kalman pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dekomposisi Kalman pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk dekomposisi Kalman pengantar yang memuat dekomposisi Kalman pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n diterapkan pada dekomposisi Kalman pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dekomposisi Kalman pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dekomposisi Kalman pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk dekomposisi Kalman pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PID menggabungkan koreksi kini, lampau, dan antisipasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dekomposisi Kalman pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian model teoretis untuk dekomposisi Kalman pengantar. Pada akhir subbab, pembaca sanggup membedakan dekomposisi Kalman pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk dekomposisi Kalman pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar dalam model teoretis untuk dekomposisi Kalman pengantar</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dekomposisi Kalman pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk dekomposisi Kalman pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dekomposisi Kalman pengantar bertumpu pada pakem kelompok ini: fungsi transfer: rasio Laplace keluaran terhadap masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dekomposisi Kalman pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk dekomposisi Kalman pengantar diambil kasus yang memuat dekomposisi Kalman pengantar, lalu dekomposisi Kalman pengantar dikerjakan mengikuti pakem root locus Evans (1948): jejak kutub saat gain berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dekomposisi Kalman pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dekomposisi Kalman pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk dekomposisi Kalman pengantar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk dekomposisi Kalman pengantar untuk dipakai pada bab berikutnya, "Studi kasus: dekomposisi Kalman pengantar pada sistem nyata". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk dekomposisi Kalman pengantar dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi kasus: dekomposisi Kalman pengantar pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar dekomposisi Kalman pengantar; Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar; Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar; Sejarah singkat pemahaman tentang dekomposisi Kalman pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: dekomposisi Kalman pengantar pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dekomposisi Kalman pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata</li>
    <li>Pokok hubungan dasar dekomposisi Kalman pengantar pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dekomposisi Kalman pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada studi kasus: dekomposisi Kalman pengantar pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dekomposisi Kalman pengantar bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dekomposisi Kalman pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: dekomposisi Kalman pengantar pada sistem nyata diambil kasus yang memuat dekomposisi Kalman pengantar, lalu dekomposisi Kalman pengantar dikerjakan mengikuti pakem PID menggabungkan koreksi kini, lampau, dan antisipasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dekomposisi Kalman pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dekomposisi Kalman pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: dekomposisi Kalman pengantar pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dekomposisi Kalman pengantar meletakkan bekal bagi seluruh rangkaian studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: dekomposisi Kalman pengantar pada sistem nyata dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada dekomposisi Kalman pengantar, kekeliruan khas pembaca adalah tertukar antara dekomposisi Kalman pengantar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dekomposisi Kalman pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata</li>
    <li>Pokok kegagalan model dekomposisi Kalman pengantar pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dekomposisi Kalman pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Istilah penyusunnya — dekomposisi Kalman pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dekomposisi Kalman pengantar bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dekomposisi Kalman pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: dekomposisi Kalman pengantar pada sistem nyata diambil kasus yang memuat dekomposisi Kalman pengantar, lalu dekomposisi Kalman pengantar dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dekomposisi Kalman pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dekomposisi Kalman pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: dekomposisi Kalman pengantar pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dekomposisi Kalman pengantar") dan subbab berikutnya ("Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: dekomposisi Kalman pengantar pada sistem nyata dengan pakem margin gain dan fasa Bode mengukur kestabilan relatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dekomposisi Kalman pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai dekomposisi Kalman pengantar dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dekomposisi Kalman pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada studi kasus: dekomposisi Kalman pengantar pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dekomposisi Kalman pengantar bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dekomposisi Kalman pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: dekomposisi Kalman pengantar pada sistem nyata diambil kasus yang memuat dekomposisi Kalman pengantar, lalu dekomposisi Kalman pengantar dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dekomposisi Kalman pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dekomposisi Kalman pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: dekomposisi Kalman pengantar pada sistem nyata dengan pakem root locus Evans (1948): jejak kutub saat gain berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada dekomposisi Kalman pengantar, kekeliruan khas pembaca adalah tertukar antara dekomposisi Kalman pengantar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dekomposisi Kalman pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dekomposisi Kalman pengantar dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dekomposisi Kalman pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada studi kasus: dekomposisi Kalman pengantar pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dekomposisi Kalman pengantar diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dekomposisi Kalman pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dekomposisi Kalman pengantar dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada dekomposisi Kalman pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dekomposisi Kalman pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dekomposisi Kalman pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dekomposisi Kalman pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dekomposisi Kalman pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dekomposisi Kalman pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada studi kasus: dekomposisi Kalman pengantar pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dekomposisi Kalman pengantar diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dekomposisi Kalman pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dekomposisi Kalman pengantar dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada dekomposisi Kalman pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dekomposisi Kalman pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dekomposisi Kalman pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang dekomposisi Kalman pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dekomposisi Kalman pengantar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada dekomposisi Kalman pengantar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan dekomposisi Kalman pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dekomposisi Kalman pengantar dipahami mengikuti pakem kelompok Teori Sistem Kendali — galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (dekomposisi Kalman pengantar) diurai lebih dulu, sebab kekeliruan pada studi kasus: dekomposisi Kalman pengantar pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dekomposisi Kalman pengantar bertumpu pada pakem kelompok ini: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dekomposisi Kalman pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: dekomposisi Kalman pengantar pada sistem nyata diambil kasus yang memuat dekomposisi Kalman pengantar, lalu dekomposisi Kalman pengantar dikerjakan mengikuti pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dekomposisi Kalman pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dekomposisi Kalman pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar") dan subbab berikutnya ("Sintesis sementara mengenai dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai dekomposisi Kalman pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: dekomposisi Kalman pengantar pada sistem nyata dengan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai dekomposisi Kalman pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dekomposisi Kalman pengantar secara tepat dalam rangkaian studi kasus: dekomposisi Kalman pengantar pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan dekomposisi Kalman pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dekomposisi Kalman pengantar dalam studi kasus: dekomposisi Kalman pengantar pada sistem nyata</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dekomposisi Kalman pengantar sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Pembaca dikenalkan pada kosakata pokoknya — dekomposisi Kalman pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: dekomposisi Kalman pengantar pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dekomposisi Kalman pengantar diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dekomposisi Kalman pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dekomposisi Kalman pengantar dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada dekomposisi Kalman pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dekomposisi Kalman pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dekomposisi Kalman pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: dekomposisi Kalman pengantar pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam dekomposisi Kalman pengantar" sebagai bekal masuk; tanpa bekal itu, dekomposisi Kalman pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: dekomposisi Kalman pengantar pada sistem nyata untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dekomposisi Kalman pengantar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal); Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal); Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal); Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai keterbatasan pengukuran (sensor minimal) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung keterbatasan pengukuran (sensor minimal) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti keterbatasan pengukuran (sensor minimal) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (keterbatasan pengukuran (sensor minimal)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur keterbatasan pengukuran (sensor minimal) diringkas oleh pakem kelompok berikut: margin gain dan fasa Bode mengukur kestabilan relatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi keterbatasan pengukuran (sensor minimal) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus keterbatasan pengukuran (sensor minimal) dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada keterbatasan pengukuran (sensor minimal), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data keterbatasan pengukuran (sensor minimal) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang keterbatasan pengukuran (sensor minimal) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, keterbatasan pengukuran (sensor minimal) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil keterbatasan pengukuran (sensor minimal) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Pada akhir subbab, pembaca sanggup membedakan keterbatasan pengukuran (sensor minimal) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal)</li>
    <li>Pokok kegagalan model keterbatasan pengukuran (sensor minimal) pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah keterbatasan pengukuran (sensor minimal), dibaca persis dalam pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — keterbatasan pengukuran (sensor minimal) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks keterbatasan pengukuran (sensor minimal).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) yang memuat keterbatasan pengukuran (sensor minimal): diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada keterbatasan pengukuran (sensor minimal) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada keterbatasan pengukuran (sensor minimal) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal)") dan subbab berikutnya ("Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Pada akhir subbab, pembaca sanggup membedakan keterbatasan pengukuran (sensor minimal) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal) dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah keterbatasan pengukuran (sensor minimal), dibaca persis dalam pakem kelompok Teori Sistem Kendali: galat tunak ditentukan tipe sistem dan bentuk masukan. Unsur istilah yang menyusunnya (keterbatasan pengukuran (sensor minimal)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks keterbatasan pengukuran (sensor minimal).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) yang memuat keterbatasan pengukuran (sensor minimal): diketahui dan ditanyakan ditulis lebih dulu, pakem root locus Evans (1948): jejak kutub saat gain berubah diterapkan pada keterbatasan pengukuran (sensor minimal) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada keterbatasan pengukuran (sensor minimal) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada keterbatasan pengukuran (sensor minimal), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem fungsi transfer: rasio Laplace keluaran terhadap masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil keterbatasan pengukuran (sensor minimal) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal) dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal)</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti keterbatasan pengukuran (sensor minimal) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: margin gain dan fasa Bode mengukur kestabilan relatif. Istilah penyusunnya — keterbatasan pengukuran (sensor minimal) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur keterbatasan pengukuran (sensor minimal) diringkas oleh pakem kelompok berikut: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi keterbatasan pengukuran (sensor minimal) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus keterbatasan pengukuran (sensor minimal) dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada keterbatasan pengukuran (sensor minimal), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data keterbatasan pengukuran (sensor minimal) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang keterbatasan pengukuran (sensor minimal) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)") dan subbab berikutnya ("Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil keterbatasan pengukuran (sensor minimal) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai keterbatasan pengukuran (sensor minimal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan keterbatasan pengukuran (sensor minimal) secara tepat dalam rangkaian batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Pada akhir subbab, pembaca sanggup membedakan keterbatasan pengukuran (sensor minimal) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai keterbatasan pengukuran (sensor minimal) dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal)</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti keterbatasan pengukuran (sensor minimal) sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Istilah penyusunnya — keterbatasan pengukuran (sensor minimal) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur keterbatasan pengukuran (sensor minimal) diringkas oleh pakem kelompok berikut: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi keterbatasan pengukuran (sensor minimal) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus keterbatasan pengukuran (sensor minimal) dari awal sampai akhir: rumusan soal, penerapan pakem PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak pada keterbatasan pengukuran (sensor minimal), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data keterbatasan pengukuran (sensor minimal) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang keterbatasan pengukuran (sensor minimal) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang keterbatasan pengukuran (sensor minimal)" sebagai bekal masuk; tanpa bekal itu, keterbatasan pengukuran (sensor minimal) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang keterbatasan pengukuran (sensor minimal) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil keterbatasan pengukuran (sensor minimal) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Ruang Keadaan: Controllability, Observability, dan Pole Placement" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — margin gain dan fasa Bode mengukur kestabilan relatif. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem fungsi transfer: rasio Laplace keluaran terhadap masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement dengan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem root locus Evans (1948): jejak kutub saat gain berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PID menggabungkan koreksi kini, lampau, dan antisipasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: root locus Evans (1948): jejak kutub saat gain berubah. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem galat tunak ditentukan tipe sistem dan bentuk masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: margin gain dan fasa Bode mengukur kestabilan relatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem galat tunak ditentukan tipe sistem dan bentuk masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement dengan pakem fungsi transfer: rasio Laplace keluaran terhadap masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teori Sistem Kendali — fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem margin gain dan fasa Bode mengukur kestabilan relatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement dengan pakem galat tunak ditentukan tipe sistem dan bentuk masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teori Sistem Kendali: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PID menggabungkan koreksi kini, lampau, dan antisipasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem galat tunak ditentukan tipe sistem dan bentuk masukan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem margin gain dan fasa Bode mengukur kestabilan relatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teori Sistem Kendali: fungsi transfer: rasio Laplace keluaran terhadap masukan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: galat tunak ditentukan tipe sistem dan bentuk masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: ruang Keadaan: Controllability, Observability, dan Pole Placement. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Teori Sistem Kendali. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
