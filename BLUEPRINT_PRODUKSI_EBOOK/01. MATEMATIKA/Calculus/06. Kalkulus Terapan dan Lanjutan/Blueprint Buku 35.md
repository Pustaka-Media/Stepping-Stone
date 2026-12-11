<h1>Pengantar Persamaan Diferensial Biasa: Formulasi dan Model Dasar</h1>

<p><strong>Catatan:</strong> Batas: pengantar persamaan diferensial biasa orde satu — istilah dan orde, formulasi model, solusi eksponensial dan logistik, masalah nilai awal, persamaan linear dengan faktor pengintegral, pemeriksaan solusi, bidang arah, tinjauan keberadaan, solusi implisit, kasus khusus tanpa salah satu peubah, analisis dimensi, serta studi kasus; orde tinggi menjadi milik Buku 36, sistem menjadi milik Buku 37, dan metode lanjut beserta persamaan diferensial parsial menjadi milik cabang Persamaan Diferensial.</p>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membuka cara kerja dengan persamaan diferensial pada tingkat kalkulus. Rangkaiannya meliputi istilah dan orde persamaan, formulasi model dari masalah nyata, solusi eksponensial untuk pertumbuhan dan peluruhan, model logistik, masalah nilai awal, persamaan linear dan faktor pengintegral, pemeriksaan solusi, bidang arah dan pembacaan kualitatif, tinjauan keberadaan dan keunikan, model kimia, model fisika pendinginan dan gerak, solusi implisit, kasus khusus tanpa salah satu peubah, kesalahan umum, analisis dimensi, latihan terpadu, tinjauan peta metode, jembatan ke orde tinggi dan sistem, serta studi kasus formulasi lengkap.</p>

<details>
<summary><h2>Bab 1: Pengantar PDB: Konsep, Notasi, dan Orde Persamaan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya menyangkut persamaan diferensial biasa orde satu. Persamaan diferensial parsial dan teori keberadaan yang formal tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial sebagai persamaan yang memuat turunan fungsi, lalu menata istilah yang dipakai sepanjang buku: orde, kelinearan, solusi umum, dan solusi khusus.</p>

  <details>
  <summary><h3>A. Apa yang membedakan PDB dari persamaan biasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ciri persamaan diferensial dan membedakannya dari persamaan aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Adanya turunan</li>
    <li>Fungsi sebagai jawaban</li>
    <li>Bukan bilangan sebagai jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan diferensial memuat turunan fungsi yang belum diketahui. Jawabannya bukan sebuah bilangan, melainkan sebuah fungsi yang memenuhi persamaan itu pada suatu selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah persamaan memuat turunan, tentukan fungsi yang dicari, lalu nyatakan selang berlakunya jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = 2x memuat turunan dan jawabannya adalah fungsi y = x² + C. Latihan: tentukan jawaban persamaan y' = 3x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang memuat turunan parsial; hanya turunan biasa yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kalkulus turunan dan integral Buku 01–02 serta membuka cara kerja baru. Sumber: Paul's Online Math Notes, *Differential Equations — Definitions*, definisi PDB, orde, linearitas, dan penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab persamaan diferensial dengan sebuah bilangan karena terbiasa pada persamaan aljabar.</p>

  </details>

  <details>
  <summary><h3>B. Notasi turunan yang dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu berpindah antara notasi aksen, notasi Leibniz, dan notasi dengan titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi y′</li>
    <li>Notasi dy/dx</li>
    <li>Notasi titik untuk waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan dapat ditulis dengan aksen, dengan bentuk dy/dx yang menegaskan peubah bebasnya, atau dengan titik bila peubah bebasnya waktu. Ketiga notasi menyatakan hal yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan peubah bebasnya, pilih notasi yang paling menjelaskan, lalu pakai satu notasi secara konsisten dalam satu soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dy/dx = 2x sama dengan y' = 2x pada peubah bebas x. Latihan: tulis dT/dt = −kT dengan notasi titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi turunan orde tinggi selain bentuk y'' dan d²y/dx².</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kesepakatan penulisan seluruh buku. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.1 pengertian persamaan diferensial dan ordenya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi dalam satu perhitungan sehingga peubah bebasnya menjadi kabur.</p>

  </details>

  <details>
  <summary><h3>C. Orde dan derajat persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde suatu persamaan diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan tertinggi</li>
    <li>Orde satu dan orde dua</li>
    <li>Derajat sebagai pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde persamaan diferensial adalah orde turunan tertinggi yang muncul di dalamnya. Derajat menyatakan pangkat turunan tertinggi itu setelah persamaan ditata rapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari turunan tertinggi, tentukan ordenya, lalu periksa pangkatnya bila derajat ditanyakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + 3y' + 2y = 0 berorde dua, sedangkan (y')² = x berorde satu berderajat dua. Latihan: tentukan orde dan derajat persamaan y''' = x + y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan berderajat tak tentu akibat akar; contoh diambil dari bentuk polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi penentu batas cakupan buku. Sumber: Paul's Online Math Notes, *Differential Equations — Definitions*, definisi PDB, orde, linearitas, dan penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan orde dari pangkat tertinggi, bukan dari turunan tertinggi.</p>

  </details>

  <details>
  <summary><h3>D. Kelinearan persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah persamaan linear dan tak linear pada orde satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk y′ + p(x)y = g(x)</li>
    <li>Pangkat satu pada y</li>
    <li>Larangan hasil kali y dan y′</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan orde satu disebut linear bila dapat ditulis dengan y dan y' berpangkat satu serta tidak memuat hasil kali keduanya. Bentuk baku linear adalah y' + p(x)y = g(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tata persamaan ke bentuk baku, periksa pangkat y dan y', lalu simpulkan linearnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' + 2xy = x² linear, sedangkan y' = y² tak linear. Latihan: periksa kelinearan persamaan y' + y sin x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas linearisasi persamaan tak linear; hanya penggolongan yang dilakukan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menentukan metode yang boleh dipakai pada Bab 6. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 dasar persamaan diferensial dan istilahnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut persamaan linear hanya karena fungsi x-nya sederhana, tanpa memeriksa pangkat y.</p>

  </details>

  <details>
  <summary><h3>E. Solusi umum, solusi khusus, dan solusi singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tiga jenis solusi persamaan diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta sembarang</li>
    <li>Penentuan oleh nilai awal</li>
    <li>Solusi yang tidak tercakup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum memuat konstanta sembarang, solusi khusus diperoleh setelah konstanta itu ditentukan, sedangkan solusi singular tidak dapat diperoleh dari solusi umum dengan nilai konstanta apa pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa banyak konstanta, tentukan dengan nilai awal bila ada, lalu periksa apakah ada solusi lain yang tidak tercakup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = x² + C adalah solusi umum y' = 2x, dan C = 1 memberi solusi khusus. Latihan: tentukan konstanta dari syarat y(0) = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori kelengkapan solusi secara formal; contoh dipakai sebagai penjelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyambung ke formulasi model Bab 2. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, notasi dan tafsiran solusi PDB.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut satu solusi khusus sebagai solusi umum karena tidak memuat konstanta.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Formulasi PDB dari Masalah Nyata</h2></summary>

<p><strong>Batas bab:</strong> Model yang dibahas dibatasi pada besaran yang berubah terhadap waktu dengan laju yang dapat ditulis sebagai fungsi besaran itu. Ketergantungan pada ruang tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini melatih langkah mengubah keterangan nyata menjadi persamaan diferensial: memilih peubah, menulis laju perubahan, lalu menetapkan nilai awal.</p>

  <details>
  <summary><h3>A. Langkah baku memformulasikan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengikuti urutan langkah memformulasikan model PDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan besaran</li>
    <li>Penulisan laju</li>
    <li>Nilai awal dan satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formulasi dimulai dengan menetapkan besaran yang berubah beserta satuannya, lalu menuliskan lajunya sebagai selisih masukan dan keluaran, dan ditutup dengan nilai awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan besaran dan satuan, tuliskan laju sebagai masukan dikurangi keluaran, lalu pasang nilai awal beserta satuannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tangki, besaran Q berupa massa garam dalam gram dan lajunya ditulis Q' = masuk − keluar. Latihan: formulasikan model untuk suhu minuman yang didinginkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan lebih dari satu besaran yang saling terkait; model satu besaran dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan istilah PDB Bab 1 dan menjadi prosedur seluruh bab. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, langkah menyusun model laju masuk dan keluar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan persamaan sebelum menetapkan satuan sehingga suku-sukunya tidak sepadan.</p>

  </details>

  <details>
  <summary><h3>B. Model tangki: laju masuk dan laju keluar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan model pencampuran pada tangki.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju aliran masuk</li>
    <li>Konsentrasi keluar</li>
    <li>Volume yang berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tangki berpengaduk, laju perubahan massa zat terlarut sama dengan laju masuk dikurangi laju keluar. Laju keluar memakai konsentrasi di dalam tangki, yaitu massa dibagi volume pada saat itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis laju masuk dari aliran dan konsentrasinya, tulis laju keluar dari massa dibagi volume, lalu susun selisihnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran masuk 3 liter per menit berkonsentrasi 2 gram per liter dan aliran keluar 3 liter per menit dari tangki bervolume tetap 100 liter memberi Q' = 6 − 0,03Q. Latihan: susun model bila aliran keluar lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tangki yang tidak teraduk sempurna; pengadukan sempurna dianggap asumsi wajib.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh baku model laju. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, formulasi model tangki dan populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konsentrasi aliran masuk untuk laju keluar sehingga modelnya menjadi terlalu sederhana.</p>

  </details>

  <details>
  <summary><h3>C. Memilih peubah yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih peubah yang membuat model paling sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah besaran atau selisih</li>
    <li>Peubah waktu</li>
    <li>Pengaruh pilihan pada bentuk persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan peubah mempengaruhi bentuk persamaan. Memakai selisih terhadap nilai keseimbangan sering menyederhanakan persamaan menjadi bentuk peluruhan biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa besaran yang berubah, coba peubah asli dan peubah selisih, lalu pilih yang memberi bentuk paling sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu T dapat diganti peubah u = T − 20 sehingga model pendinginan menjadi u' = −ku. Latihan: pilih peubah untuk model tangki yang menuju keseimbangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian peubah yang mengubah satuan; satuan tetap dipertahankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi keterampilan formulasi. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.1 pemodelan dengan persamaan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti peubah tanpa menyebutkan hubungannya dengan besaran asal sehingga hasilnya sulit ditafsirkan.</p>

  </details>

  <details>
  <summary><h3>D. Menyertakan asumsi secara tertulis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan asumsi model secara terbuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi pengadukan</li>
    <li>Asumsi laju tetap</li>
    <li>Batas keberlakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap model memuat asumsi yang menyederhanakan kenyataan. Asumsi itu perlu ditulis karena menentukan batas keberlakuan hasil model.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar asumsi yang dipakai, tuliskan bersama persamaannya, lalu tandai keadaan yang melanggarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model tangki mengasumsikan pengadukan sempurna dan laju aliran tetap. Latihan: tuliskan asumsi model pendinginan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model yang memasukkan gangguan acak; asumsi dianggap pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi kebiasaan wajib. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 pemodelan pertumbuhan dan peluruhan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan asumsi lalu memakai hasil model di luar keadaan yang diandaikan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesesuaian satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesepadanan satuan pada kedua ruas model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan laju</li>
    <li>Satuan suku</li>
    <li>Penemuan kekeliruan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan pada kedua ruas harus sama. Pemeriksaan satuan menangkap kekeliruan yang tidak terlihat dari bentuk aljabar, misalnya laju yang tertukar dengan besaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan tiap suku, bandingkan kedua ruas, lalu perbaiki suku yang satuannya tidak sepadan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Q' = 6 − 0,03Q, suku 6 bersatuan gram per menit dan 0,03Q juga gram per menit. Latihan: periksa satuan model pendinginan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas analisis dimensi yang lebih rinci; pemeriksaan satuan dasar dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke solusi eksponensial Bab 3. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, langkah menyusun model laju masuk dan keluar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan karena angkanya tampak masuk akal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Solusi Eksponensial: Pertumbuhan dan Peluruhan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada laju sebanding dengan besaran, tanpa batas daya tampung. Model dengan batas itu dibahas pada Bab 4.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan persamaan laju sebanding dengan besaran itu sendiri, lalu memakai penyelesaiannya pada pertumbuhan populasi, peluruhan zat radioaktif, dan bunga majemuk.</p>

  <details>
  <summary><h3>A. Menyelesaikan y′ = ky</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan laju sebanding besaran beserta nilai awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan peubah</li>
    <li>Konstanta integrasi</li>
    <li>Penentuan konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan y' = ky diselesaikan dengan memisahkan peubah sehingga muncul bentuk logaritma, lalu dieksponensialkan. Nilai awal menentukan konstanta yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan peubah, integrasikan kedua ruas, eksponensialkan, lalu tentukan konstanta dari nilai awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = 3y dengan y(0) = 2 memberi y = 2e^{3t}, sehingga y(1) = 40,171. Latihan: selesaikan y' = 0,5y dengan y(0) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian dengan deret; pemisahan peubah dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi model Bab 2 dan menjadi rumus dasar bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, penyelesaian y' = ky dengan nilai awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta integrasi setelah eksponensialkan sehingga bentuk jawabannya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Tetapan laju dan waktu ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tetapan laju dan menghitung waktu ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda tetapan laju</li>
    <li>Waktu ganda</li>
    <li>Hubungan dengan laju persen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tetapan laju positip menandakan pertumbuhan dan tetapan negatif menandakan peluruhan. Waktu ganda adalah lama waktu agar besaran berlipat dua, yang hanya bergantung pada tetapan laju.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tanda tetapan, hitung waktu ganda sebagai logaritma dua dibagi tetapan, lalu tafsirkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju 5 persen per tahun memberi waktu ganda sekitar 13,86 tahun. Latihan: hitung waktu ganda untuk laju 8 persen per tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju yang berubah terhadap waktu; tetapan laju dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi tafsiran praktis. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh populasi dan peluruhan zat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap waktu ganda bergantung pada besaran awal, padahal tidak.</p>

  </details>

  <details>
  <summary><h3>C. Peluruhan radioaktif dan waktu paruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai waktu paruh untuk menentukan tetapan peluruhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu paruh</li>
    <li>Tetapan negatif</li>
    <li>Sisa setelah selang tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu paruh adalah lama waktu agar separuh zat meluruh. Dari waktu paruh, tetapan peluruhan dihitung sebagai logaritma dua dibagi waktu paruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan waktu paruh, hitung tetapan peluruhannya, lalu hitung sisa zat pada waktu yang ditanyakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karbon-14 berwaktu paruh 5730 tahun memberi tetapan 0,00012097 per tahun dan sisa 29,83 persen setelah 10000 tahun. Latihan: hitung sisa setelah 20000 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rantai peluruhan berantai; satu zat dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi contoh peluruhan baku. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 model pertumbuhan dan peluruhan eksponensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda positif pada tetapan peluruhan sehingga zatnya bertambah.</p>

  </details>

  <details>
  <summary><h3>D. Bunga majemuk kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan bunga majemuk kontinu dengan persamaan diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju bunga</li>
    <li>Perbandingan dengan bunga tahunan</li>
    <li>Nilai setelah t tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bunga majemuk kontinu mengandaikan bunga ditambahkan setiap saat sehingga saldo memenuhi S' = rS. Penyelesaiannya adalah eksponensial, dan nilainya lebih tinggi daripada bunga tahunan pada laju yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan laju dan saldo awal, selesaikan S' = rS, lalu bandingkan hasilnya dengan bunga tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saldo 1000 dengan laju 6 persen kontinu menjadi 1061,84 setelah satu tahun, sedangkan bunga tahunan memberi 1060. Latihan: hitung untuk laju 10 persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bunga majemuk bulanan secara rinci; hanya dua bentuk dibandingkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi penerapan keuangan sederhana. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 persamaan diferensial pertumbuhan dan peluruhan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus bunga tahunan untuk kasus kontinu sehingga hasilnya sedikit terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa jawaban model eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa jawaban model eksponensial dengan turunan dan nilai awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ke persamaan</li>
    <li>Pemeriksaan nilai awal</li>
    <li>Pemeriksaan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban model diperiksa dengan menurunkan kembali fungsinya dan mensubstitusikannya ke persamaan, lalu memeriksa nilai awalnya. Pemeriksaan tanda memastikan arah pertumbuhan atau peluruhan benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan jawaban, substitusikan, periksa nilai awal, lalu periksa tanda tetapan lajunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 2e^{3t} memberi y' = 6e^{3t} = 3y dan y(0) = 2 sehingga jawabannya benar. Latihan: periksa jawaban y = 4e^{0,5t}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan data; pemeriksaan aljabar dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke model logistik Bab 4. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh populasi dan peluruhan zat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa nilai awal saja tanpa memeriksa apakah persamaannya dipenuhi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model Pertumbuhan Logistik dan Keterbatasan Lingkungan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model dengan daya tampung tetap. Daya tampung yang berubah terhadap waktu tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan model pertumbuhan yang dibatasi daya tampung lingkungan, menyelesaikan persamaannya, dan menafsirkan bentuk kurva S yang dihasilkan.</p>

  <details>
  <summary><h3>A. Mengapa pertumbuhan eksponensial tidak bertahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa model eksponensial perlu dibatasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan tanpa batas</li>
    <li>Keterbatasan sumber daya</li>
    <li>Perbandingan dengan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model eksponensial meramalkan pertumbuhan tanpa batas, sedangkan lingkungan memiliki daya tampung terbatas. Karena itu laju perlu dikurangi ketika populasi mendekati batas itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa perilaku jangka panjang model eksponensial, bandingkan dengan daya tampung, lalu susun bentuk laju yang mengecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: populasi 10 dengan laju 50 persen per tahun akan melewati 100 dalam waktu sekitar 4,61 tahun menurut model eksponensial. Latihan: hitung kapan populasi mencapai 1000.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan penundaan waktu; laju dianggap bergantung pada keadaan saat itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan solusi eksponensial Bab 3 dan menjadi alasan model logistik. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh populasi dengan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model eksponensial untuk jangka panjang lalu menyimpulkan populasinya tak terbatas.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk persamaan logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan logistik dan menjelaskan arti tiap faktornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapan laju</li>
    <li>Daya tampung K</li>
    <li>Faktor (1 − y/K)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan logistik ditulis y' = ry(1 − y/K) dengan K daya tampung. Faktor kurung membuat laju mengecil ketika y mendekati K dan menjadi nol tepat di K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan r dan K dari keterangan soal, tulis persamaannya, lalu periksa nilai laju di y = 0 dan y = K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r = 0,5 dan K = 100 memberi y' = 0,5y(1 − y/100). Latihan: tulis persamaan untuk r = 0,2 dan K = 500.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran r dan K dari data; keduanya dianggap diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk baku model. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 model logistik dan daya tampung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan K di pembilang sehingga faktor pembatasnya berbalik arah.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan persamaan logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan logistik dengan pemisahan peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian pecahan</li>
    <li>Konstanta dari nilai awal</li>
    <li>Bentuk akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian logistik memerlukan penguraian pecahan agar pemisahan peubah dapat diintegralkan. Bentuk akhirnya memuat eksponensial di penyebut sehingga populasi mendekati K dari bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan peubah, uraikan pecahan, integrasikan, tentukan konstanta dari nilai awal, lalu tata ke bentuk akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan r = 0,5, K = 100, dan y(0) = 10 diperoleh y = 100/(1 + 9e^{−0,5t}). Latihan: hitung y(5) dari rumus itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian dengan substitusi Bernoulli; pemisahan peubah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi inti perhitungan bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, bentuk logistik dan penyelesaiannya lewat pemisahan peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menentukan konstanta dari nilai awal sehingga kurvanya bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan kurva S dan titik belok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca bentuk kurva logistik beserta titik beloknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan awal cepat</li>
    <li>Titik belok di K/2</li>
    <li>Pendataran menuju K</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva logistik menanjak cepat pada awalnya, lalu melambat setelah melewati titik belok di y = K/2, dan mendatar menuju K. Titik belok itu menandai laju pertumbuhan terbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung y pada beberapa waktu, tentukan letak laju terbesar, lalu gambar bentuk kurvanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model dengan K = 100, titik belok terjadi di y = 50 yang dicapai sekitar waktu 4,39. Latihan: tentukan titik belok untuk K = 500.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran titik belok dari data; nilainya dihitung dari model.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi tafsiran bentuk. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 model pertumbuhan dengan batas daya tampung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap laju terbesar terjadi di awal, padahal terjadi di K/2.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan model eksponensial dan logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua model pada data yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan jangka pendek</li>
    <li>Perbedaan jangka panjang</li>
    <li>Pemilihan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada jangka pendek kedua model hampir sama karena faktor pembatas masih dekat satu. Pada jangka panjang keduanya berbeda jauh: eksponensial terus naik, sedangkan logistik mendatar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua model pada beberapa waktu, bandingkan selisihnya, lalu pilih model yang sesuai keadaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y(0) = 10 dan r = 0,5, model eksponensial memberi 121,8 di t = 5, sedangkan logistik memberi 57,5. Latihan: bandingkan keduanya di t = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji kecocokan statistik; perbandingan nilai dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke masalah nilai awal Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 model logistik dan daya tampung.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model logistik untuk data jangka pendek lalu menyimpulkan pertumbuhannya sudah terbatas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Masalah Nilai Awal dan Penentuan Konstanta</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan orde satu sehingga hanya ada satu konstanta yang perlu ditentukan. Syarat awal berupa nilai turunan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini membahas cara memilih satu solusi dari keluarga solusi melalui syarat awal, termasuk akibat syarat yang mustahil dan syarat yang memberi lebih dari satu jawaban.</p>

  <details>
  <summary><h3>A. Bentuk masalah nilai awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan masalah nilai awal secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dan syarat</li>
    <li>Titik awal</li>
    <li>Selang berlakunya jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai awal terdiri atas persamaan diferensial dan satu syarat berbentuk y(t₀) = y₀. Pasangan itu memilih satu solusi khusus dari keluarga solusi umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan, tulis syarat beserta titiknya, lalu tentukan selang tempat jawaban berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = 2y dengan y(0) = 3 adalah masalah nilai awal dengan satu syarat. Latihan: tulis masalah nilai awal untuk y' = −y dengan y(1) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah syarat batas di dua titik; hanya satu titik awal yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan solusi umum Bab 1 dan model Bab 3–4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 masalah nilai awal orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan syarat awal tanpa menyebut titiknya sehingga konstanta tidak dapat ditentukan.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan konstanta dari syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan konstanta solusi umum dengan mensubstitusikan syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi t₀</li>
    <li>Penyelesaian konstanta</li>
    <li>Penulisan jawaban akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta ditentukan dengan memasukkan nilai t₀ ke solusi umum dan menyamakannya dengan y₀. Setelah konstanta diperoleh, jawaban khusus ditulis tanpa konstanta sembarang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan titik awal ke solusi umum, selesaikan konstantanya, lalu tulis jawaban khususnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi umum y = Ce^{2t} dengan y(0) = 3 memberi C = 3 sehingga y = 3e^{2t}. Latihan: tentukan C untuk y(1) = 5 pada persamaan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penentuan konstanta dari dua syarat; orde satu hanya memerlukan satu syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prosedur baku. Sumber: Paul's Online Math Notes, *Differential Equations — Definitions*, perbedaan solusi umum dan solusi yang memenuhi nilai awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan syarat awal ke turunan, bukan ke fungsi solusinya.</p>

  </details>

  <details>
  <summary><h3>C. Syarat awal yang mustahil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali syarat awal yang tidak dapat dipenuhi solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian yang bertentangan</li>
    <li>Pembagian oleh nol</li>
    <li>Kesimpulan tidak ada solusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian syarat awal tidak dapat dipenuhi karena menghasilkan persamaan yang bertentangan, misalnya nilai nol pada solusi yang tidak pernah nol. Keadaan itu berarti masalahnya tidak memiliki solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan syarat, periksa apakah persamaannya dapat diselesaikan, lalu simpulkan ada atau tidaknya solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = Ce^{2t} tidak dapat memenuhi y(0) = 0 kecuali C = 0, sehingga y ≡ 0 adalah satu-satunya kemungkinan. Latihan: periksa syarat y(0) = −1 pada solusi y = e^{t}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kriteria keberadaan yang formal; pemeriksaan aljabar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi peringatan penting. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 masalah nilai awal dan solusi khusus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan nilai konstanta yang tidak ada agar syaratnya terpenuhi.</p>

  </details>

  <details>
  <summary><h3>D. Syarat awal pada persamaan tak linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat awal pada solusi tak linear dan memperhatikan cabangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang solusi</li>
    <li>Tanda akar</li>
    <li>Pemilihan cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan tak linear dapat menghasilkan solusi berbentuk akar atau pecahan sehingga ada beberapa cabang. Syarat awal memilih cabang yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan solusi umum, periksa cabang yang tersedia, pilih cabang yang memenuhi syarat, lalu periksa selangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y² dengan y(0) = 1 memberi y = 1/(1 − t) yang hanya berlaku untuk t < 1. Latihan: tentukan cabang untuk y(0) = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perlekatan cabang solusi; pemilihan cabang dilakukan lewat syarat awal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi contoh solusi yang berhenti berlaku. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, penerapan syarat awal pada solusi umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai solusi di luar selang berlakunya sehingga nilainya meloncat tak berhingga.</p>

  </details>

  <details>
  <summary><h3>E. Selang berlakunya jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang tempat jawaban masalah nilai awal berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik singular</li>
    <li>Batas selang</li>
    <li>Pemeriksaan jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang berlaku dibatasi oleh titik tempat jawaban tidak terdefinisi atau oleh titik awal penyelesaian. Di luar selang itu, rumus jawaban tidak lagi mewakili solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik singular, tentukan selang yang memuat titik awal, lalu periksa jawaban di dalam selang itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jawaban y = 1/(1 − t) berlaku pada selang t < 1 karena di t = 1 penyebutnya nol. Latihan: tentukan selang untuk y = 1/(2 − t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perpanjangan solusi melewati titik singular; batas selang dianggap tegas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke persamaan linear Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 masalah nilai awal orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut jawaban berlaku untuk semua t padahal ada titik singular.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: PDB Linear Orde Satu dan Faktor Persekutuan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya menyangkut persamaan linear berbentuk y′ + p(t)y = g(t) dengan p dan g kontinu. Persamaan Bernoulli dan substitusi lain tidak dibahas di buku ini.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan persamaan linear orde satu dengan faktor pengintegral, yaitu pengali yang membuat ruas kiri menjadi turunan hasil kali.</p>

  <details>
  <summary><h3>A. Bentuk baku persamaan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menata persamaan linear ke bentuk baku yang siap diselesaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien satu pada y′</li>
    <li>Fungsi p dan g</li>
    <li>Pembagian koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku menempatkan koefisien y' menjadi satu, sehingga fungsi p(t) dan g(t) dapat dibaca langsung. Persamaan yang belum berbentuk baku perlu dibagi koefisien y' lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan suku y ke ruas kiri, bagi dengan koefisien y', lalu baca p(t) dan g(t) dari hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2y' + 4y = 6 ditata menjadi y' + 2y = 3 dengan p = 2 dan g = 3. Latihan: tata xy' − y = x² ke bentuk baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan dengan koefisien nol pada y'; keadaan itu dianggap kasus terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kelinearan Bab 1 dan menjadi syarat seluruh langkah berikutnya. Sumber: Paul's Online Math Notes, *Differential Equations — Linear Equations*, penurunan faktor pengintegral dan langkah penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan yang belum berbentuk baku sehingga p(t) yang dibaca keliru.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun faktor pengintegral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun faktor pengintegral dari fungsi p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksponensial</li>
    <li>Integral p tanpa konstanta</li>
    <li>Penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengintegral adalah eksponensial dari integral p(t). Konstanta integrasi tidak perlu disertakan karena hanya mengalikan seluruh persamaan dengan tetapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung integral p, eksponensialkan hasilnya, lalu sederhanakan bila mungkin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 2 memberi faktor e^{2t}, sedangkan p = 1/t memberi faktor t. Latihan: susun faktor untuk p = 3/t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas faktor yang memuat nilai mutlak secara rinci; bentuk positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kunci metode. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.5 persamaan linear orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta integrasi pada faktor sehingga persamaan menjadi berbelit tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>C. Mengalikan dan mengenali turunan hasil kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah ruas kiri menjadi turunan hasil kali setelah dikalikan faktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian seluruh persamaan</li>
    <li>Pengenalan hasil kali</li>
    <li>Pemeriksaan langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah dikalikan faktor pengintegral, ruas kiri persamaan menjadi turunan dari hasil kali faktor dengan y. Bentuk itu memungkinkan kedua ruas diintegralkan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan seluruh persamaan dengan faktor, tulis ruas kiri sebagai turunan hasil kali, lalu periksa kesesuaiannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' + 2y = 4 dikalikan e^{2t} memberi (e^{2t}y)' = 4e^{2t}. Latihan: lakukan hal yang sama untuk y' + 3y = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aturan hasil kali secara formal; pengenalan pola dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi langkah yang paling rawan kekeliruan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.5 persamaan linear dan faktor pengintegral.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya ruas kiri sehingga persamaan tidak lagi setara.</p>

  </details>

  <details>
  <summary><h3>D. Mengintegralkan dan menentukan konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan linear sampai bentuk akhir dan menentukan konstantanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi kedua ruas</li>
    <li>Pembagian dengan faktor</li>
    <li>Penerapan syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua ruas diintegralkan setelah ruas kiri menjadi turunan hasil kali. Hasilnya dibagi faktor pengintegral, lalu konstanta ditentukan dari syarat awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan kedua ruas, bagi dengan faktor, tentukan konstanta dari syarat awal, lalu tulis jawabannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' + 2y = 4 dengan y(0) = 1 memberi y = 2 − e^{−2t}. Latihan: tentukan jawaban untuk y(1) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jawaban berbentuk integral yang tidak elementer; contoh dipilih yang terintegralkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi penyelesaian lengkap metode. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, penyelesaian linear dengan faktor pengintegral.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktor pengintegral sehingga konstanta larut dalam eksponensial.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan faktor pengintegral pada model tangki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai faktor pengintegral pada model pencampuran dengan volume berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume berubah</li>
    <li>Faktor bergantung waktu</li>
    <li>Hasil dan tafsirannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tangki dengan laju masuk dan keluar berbeda, volume berubah sehingga faktor pengintegralnya bergantung waktu. Model itu menjadi linear dengan p = laju keluar dibagi volume.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun model laju, tata ke bentuk baku, susun faktor, selesaikan, lalu tafsirkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran masuk 5 liter per menit berkonsentrasi 10 gram per liter dan aliran keluar 4 liter per menit dari tangki 200 liter memberi Q' + 4Q/(200 + t) = 50. Latihan: hitung laju awal perubahan Q bila Q = 1000 gram.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tangki yang meluap; volume dianggap masih tertampung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan model tangki Bab 2. Sumber: Paul's Online Math Notes, *Differential Equations — Linear Equations*, penurunan faktor pengintegral dan langkah penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai volume tetap padahal laju masuk dan keluar berbeda.</p>

  </details>

  <details>
  <summary><h3>F. Membandingkan dengan pemisahan peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara pemisahan peubah dan faktor pengintegral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan terpisah</li>
    <li>Persamaan linear</li>
    <li>Pilihan yang lebih singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan yang dapat dipisah lebih cepat diselesaikan dengan pemisahan peubah, sedangkan persamaan linear yang tidak terpisah menuntut faktor pengintegral. Kedua cara memberi jawaban yang sama bila keduanya berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah peubahnya dapat dipisah, bila tidak gunakan faktor pengintegral, lalu periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = 2ty terpisah, sedangkan y' + 2y = 4 tidak terpisah. Latihan: tentukan cara untuk y' + y = t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan panjang perhitungan secara rinci; pilihan didasarkan pada keterpisahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke pemeriksaan solusi Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.5 persamaan linear orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pemisahan peubah pada persamaan linear yang tidak terpisah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keselarasan dan Pemeriksaan Solusi PDB</h2></summary>

<p><strong>Batas bab:</strong> Pemeriksaan bersifat aljabar dan kualitatif. Pembuktian keberadaan solusi tidak dibahas; yang dilatih adalah memastikan jawaban yang diperoleh benar.</p>

<p><strong>Catatan:</strong> Bab ini melatih pemeriksaan jawaban persamaan diferensial lewat substitusi, pemeriksaan nilai awal, dan pemeriksaan perilaku jawaban terhadap model yang diwakilinya.</p>

  <details>
  <summary><h3>A. Memeriksa dengan substitusi langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa solusi dengan mensubstitusikannya ke persamaan asal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan jawaban</li>
    <li>Substitusi</li>
    <li>Penyederhanaan sampai identitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan dilakukan dengan menurunkan jawaban, lalu memasukkan jawaban dan turunannya ke persamaan asal. Bila diperoleh identitas, jawaban itu benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan jawaban, substitusikan ke persamaan, sederhanakan, lalu simpulkan benar atau salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 2 − e^{−2t} memberi y' + 2y = 2e^{−2t} + 4 − 2e^{−2t} = 4 sehingga memenuhi persamaan. Latihan: periksa y = 1/3 + Ce^{−3t}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penyelesaian Bab 3 sampai Bab 6 dan menjadi kebiasaan wajib. Sumber: Paul's Online Math Notes, *Differential Equations — Definitions*, pemeriksaan solusi dengan substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban benar karena bentuknya mirip contoh, tanpa mensubstitusikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa pemenuhan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah jawaban memenuhi syarat awal yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik awal</li>
    <li>Kesesuaian nilai</li>
    <li>Pemeriksaan konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal diperiksa dengan memasukkan titik awalnya ke jawaban. Bila nilainya tidak sesuai, konstanta pada jawaban perlu ditentukan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan titik awal ke jawaban, bandingkan dengan nilai yang diminta, lalu perbaiki konstantanya bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 2 − e^{−2t} di t = 0 memberi 1 sesuai syarat y(0) = 1. Latihan: periksa syarat y(0) = 3 pada jawaban yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan syarat awal pada titik singular; titik awal dianggap di dalam selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pemeriksaan kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 pemeriksaan solusi dan syarat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa syarat awal dengan memasukkan nilai y, bukan nilai t.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa keselarasan dengan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah jawaban selaras dengan perilaku yang diharapkan model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah perubahan</li>
    <li>Nilai keseimbangan</li>
    <li>Kewajaran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban harus selaras dengan model: besaran yang seharusnya bertambah tidak boleh menurun, dan nilai keseimbangan harus tercapai bila model meramalkannya. Ketidakselarasan menandakan kekeliruan tanda atau konstanta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa arah perubahan, hitung nilai keseimbangan, bandingkan dengan ramalan model, lalu telusuri kekeliruan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tangki dengan masukan 50 gram per menit dan Q = 1000 gram, laju awalnya 30 gram per menit sehingga Q masih bertambah. Latihan: periksa arah perubahan bila Q = 3000 gram.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan statistik terhadap data; keselarasan kualitatif yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menambah pemeriksaan kualitatif. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 pemeriksaan jawaban persamaan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban yang menurun padahal modelnya meramalkan kenaikan.</p>

  </details>

  <details>
  <summary><h3>D. Menemukan kekeliruan dari gejala pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri jenis kekeliruan dari gejala yang muncul saat pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala tanda</li>
    <li>Gejala konstanta</li>
    <li>Gejala faktor pengintegral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gejala yang muncul saat pemeriksaan menunjuk jenis kekeliruan tertentu: tanda yang berbalik biasanya berasal dari tanda p(t), nilai awal yang meleset biasanya berasal dari konstanta, dan bentuk yang tidak menyederhana biasanya berasal dari faktor pengintegral yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat gejala, cocokkan dengan jenis kekeliruan yang mungkin, lalu periksa langkah yang bersangkutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jawaban yang tidak memenuhi persamaan pada suku y menandakan kesalahan faktor pengintegral. Latihan: telusuri kekeliruan pada satu jawaban yang gagal diperiksa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penelusuran otomatis; penelusuran dilakukan langkah demi langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C serta menjadi keterampilan memperbaiki. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, pemeriksaan solusi lewat substitusi dan nilai awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh perhitungan tanpa memusatkan pemeriksaan pada langkah yang dicurigai.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun kebiasaan pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar pemeriksaan singkat untuk setiap jawaban PDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pemeriksaan</li>
    <li>Urutan kerja</li>
    <li>Pencatatan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pemeriksaan memuat tiga hal: substitusi ke persamaan, pemenuhan syarat awal, dan keselarasan dengan model. Ketiganya dikerjakan sebelum jawaban disajikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa persamaan, periksa syarat awal, periksa keselarasan, lalu catat hasilnya bersama jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jawaban y = 2 − e^{−2t} lolos ketiga pemeriksaan untuk model y' + 2y = 4 dengan y(0) = 1. Latihan: terapkan daftar itu pada satu jawaban pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan format baku; urutan tiga pemeriksaan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke bidang arah Bab 8. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 pemeriksaan jawaban persamaan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan karena jawaban sudah terlihat rapi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bidang Arah dan Pembacaan Kualitatif Solusi</h2></summary>

<p><strong>Batas bab:</strong> Pembacaan dilakukan pada persamaan orde satu yang autonom atau bergantung pada satu peubah bebas. Gambar dibuat pada kisi titik terbatas.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bidang arah sebagai gambar kemiringan solusi di setiap titik, lalu memakainya membaca perilaku solusi tanpa menyelesaikan persamaannya.</p>

  <details>
  <summary><h3>A. Menggambar medan arah dari kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kemiringan pada kisi titik dan menggambarkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi titik</li>
    <li>Nilai f(x, y)</li>
    <li>Segmen kemiringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan arah dibuat dengan menghitung nilai f(x, y) pada sejumlah titik, lalu menggambar segmen pendek dengan kemiringan sebesar nilai itu. Kumpulan segmen itu menunjukkan arah solusi di setiap titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kisi titik, hitung f di tiap titik, gambar segmen sesuai kemiringan, lalu periksa kesimetriannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk y' = x − y, titik (0; 1) memberi kemiringan −1 dan titik (1; 0) memberi kemiringan 1. Latihan: hitung kemiringan di (2; 0) dan (1; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggambaran dengan perangkat lunak; gambar tangan pada kisi kecil dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pemeriksaan solusi Bab 7 dan membuka cara membaca tanpa menyelesaikan. Sumber: Paul's Online Math Notes, *Differential Equations — Direction Fields*, cara menggambar dan membaca medan arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar segmen dengan kemiringan terbalik sehingga arah medannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Membaca kurva solusi dari medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri kurva solusi mengikuti arah medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal</li>
    <li>Penelusuran arah</li>
    <li>Bentuk kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva solusi ditelusuri dari satu titik awal dengan mengikuti arah segmen di sekitarnya. Kurva itu tidak pernah berpotongan dengan kurva solusi lain dari titik awal berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik awal, telusuri arah medan, gambar kurvanya, lalu periksa apakah bentuknya masuk akal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada y' = x − y, kurva dari (0; 1) menurun lalu mendatar mengikuti garis y = x − 1. Latihan: telusuri kurva dari titik (0; −1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketelitian gambar; bentuk kurva yang dibaca, bukan angkanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kegunaan utama medan arah. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.2 medan arah dan kurva solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menelusuri kurva melawan arah medan sehingga bentuknya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Isoklin dan garis kemiringan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan isoklin, yaitu himpunan titik dengan kemiringan sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan tetap c</li>
    <li>Persamaan isoklin</li>
    <li>Garis keseimbangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isoklin adalah himpunan titik yang memenuhi f(x, y) = c, yaitu tempat semua segmen bermiringan sama. Isoklin dengan c = 0 menunjukkan tempat solusi mendatar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan c, susun persamaan f(x, y) = c, gambar himpunannya, lalu tandai isoklin dengan c = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk y' = x − y, isoklin dengan kemiringan nol adalah garis y = x. Latihan: tentukan isoklin untuk kemiringan 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas isoklin pada persamaan tak linear yang rumit; contoh dipilih yang mudah digambar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat bantu menggambar. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, isoklin dan pembacaan medan arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap isoklin dengan kemiringan nol sebagai solusi, padahal hanya tempat solusi mendatar.</p>

  </details>

  <details>
  <summary><h3>D. Solusi keseimbangan pada persamaan autonom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan solusi keseimbangan persamaan autonom dan menilai kestabilannya secara gambar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi keseimbangan</li>
    <li>Tanda f di kiri dan kanan</li>
    <li>Kestabilan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan autonom y' = f(y), keseimbangan terjadi di titik tempat f(y) = 0. Keseimbangan stabil bila solusi di sekitarnya bergerak menuju titik itu, dan tidak stabil bila menjauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik f(y) = 0, periksa tanda f di kiri dan kanannya, lalu simpulkan arah gerak solusi di sekitar titik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan y' = y(1 − y) memiliki keseimbangan di 0 dan 1; titik 1 stabil karena solusi di bawahnya naik menuju 1. Latihan: tentukan kestabilan titik 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji turunan secara formal; pemeriksaan tanda dipakai sebagai pengganti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model logistik Bab 4 dan Subbab C serta menjadi pembacaan kestabilan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.2 bidang arah dan garis solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan dari arah medan di satu sisi saja.</p>

  </details>

  <details>
  <summary><h3>E. Kapan pembacaan kualitatif sudah cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan pembacaan medan arah memadai tanpa penyelesaian eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan yang diajukan</li>
    <li>Ketelitian yang dituntut</li>
    <li>Keterbatasan pembacaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan medan arah cukup bila pertanyaannya menyangkut perilaku jangka panjang, arah perubahan, atau letak keseimbangan. Pembacaan itu tidak cukup bila nilai solusi pada waktu tertentu dituntut dengan ketelitian tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pertanyaannya, tentukan apakah bentuk atau nilai yang dicari, lalu pilih pembacaan kualitatif atau penyelesaian eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pertanyaan tentang apakah populasi menuju 100 dapat dijawab dari medan, sedangkan pertanyaan tentang populasi pada tahun kelima memerlukan penyelesaian. Latihan: tentukan cara untuk pertanyaan tentang waktu mencapai separuh daya tampung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gabungan pembacaan kualitatif dan hitungan numerik secara rinci; pilihan cara yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke tinjauan keberadaan Bab 9. Sumber: Paul's Online Math Notes, *Differential Equations — Direction Fields*, cara menggambar dan membaca medan arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembacaan medan untuk menuntut angka yang sebenarnya tidak dapat dibaca dari gambar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keberadaan dan Keunikan Solusi: Tinjauan</h2></summary>

<p><strong>Batas bab:</strong> Teorema dinyatakan tanpa pembuktian. Pembuktian formalnya berada di luar cakupan buku ini dan diserahkan pada kajian persamaan diferensial.</p>

<p><strong>Catatan:</strong> Bab ini meninjau syarat yang menjamin masalah nilai awal memiliki solusi dan bahwa solusi itu tunggal, beserta akibat praktisnya bagi pekerjaan penyelesaian.</p>

  <details>
  <summary><h3>A. Pernyataan teorema keberadaan dan keunikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan syarat cukup keberadaan dan keunikan solusi masalah nilai awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekontinuan f</li>
    <li>Kekontinuan turunan parsial</li>
    <li>Selang jaminan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila f dan turunan parsialnya terhadap y kontinu di sekitar titik awal, masalah nilai awal memiliki solusi tunggal pada suatu selang di sekitar titik itu. Syarat ini cukup, bukan syarat perlu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kekontinuan f dan turunan parsialnya di sekitar titik awal, lalu simpulkan jaminan yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = x − y memiliki f dan turunan parsialnya kontinu di seluruh bidang sehingga solusinya tunggal di setiap titik awal. Latihan: periksa syarat itu untuk y' = √y di titik awal nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema; pernyataan dan pemakaiannya yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pembacaan medan Bab 8 dan menjadi jaminan pekerjaan penyelesaian. Sumber: Paul's Online Math Notes, *Differential Equations — Intervals of Validity*, pernyataan keberadaan dan keunikan orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat teorema sebagai syarat perlu sehingga menyimpulkan tidak ada solusi terlalu cepat.</p>

  </details>

  <details>
  <summary><h3>B. Titik tempat keunikan gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali titik tempat keunikan solusi tidak dijamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial tak terbatas</li>
    <li>Pembagian oleh nol</li>
    <li>Contoh akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan tidak dijamin di titik tempat turunan parsial f terhadap y tidak kontinu, misalnya karena pembagian oleh nol atau akar yang turunannya tak terbatas. Di titik semacam itu, dua solusi berbeda dapat melalui titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsial, cari titik tempatnya tidak kontinu, lalu periksa apakah titik awal berada di sana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = √y memiliki turunan parsial 1/(2√y) yang tak terbatas di y = 0, sehingga keunikan tidak dijamin di sana. Latihan: periksa titik awal (0; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas contoh dua solusi secara rinci; gejalanya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan praktis. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, gagasan keberadaan dan keunikan tanpa pembuktian formal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan masalah tidak memiliki solusi hanya karena keunikan tidak dijamin.</p>

  </details>

  <details>
  <summary><h3>C. Selang jaminan dan selang sebenarnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan selang yang dijamin teorema dari selang tempat jawaban sebenarnya berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang jaminan</li>
    <li>Selang jawaban</li>
    <li>Perbedaan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema menjamin solusi pada suatu selang di sekitar titik awal, tetapi selang itu tidak selalu yang terluas. Selang sebenarnya ditentukan oleh bentuk jawaban, misalnya oleh titik singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan selang jaminan dari teorema, tentukan selang jawaban dari rumusnya, lalu bandingkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y² dengan y(0) = 1 dijamin pada selang kecil, sedangkan jawabannya berlaku sampai t < 1. Latihan: tentukan selang jawaban untuk y(0) = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan selang jaminan; perbandingan dua selang yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan selang berlaku Bab 5. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan keberadaan solusi masalah nilai awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut selang jaminan sebagai selang terluas tempat jawaban berlaku.</p>

  </details>

  <details>
  <summary><h3>D. Akibat praktis bagi penyelesaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat jaminan keberadaan bagi cara bekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepastian ada solusi</li>
    <li>Pemeriksaan tetap perlu</li>
    <li>Batas penerapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila syarat terpenuhi, pencarian solusi tidak sia-sia karena solusinya pasti ada dan tunggal. Namun jawaban yang diperoleh tetap perlu diperiksa, karena jaminan tidak menunjukkan bentuk jawabannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat, kerjakan penyelesaian, periksa jawaban, lalu tentukan selang berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jaminan pada y' = x − y membuat penyelesaian y = x − 1 + 2e^{−x} dapat dipercaya sebagai satu-satunya solusi. Latihan: periksa jaminan untuk satu masalah pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang tidak memenuhi syarat namun tetap memiliki solusi; kasus itu disebut sebagai kemungkinan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menyambung ke model terapan Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 catatan keunikan solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jaminan teorema menggantikan pemeriksaan jawaban.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa syarat sebelum memilih metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat keberadaan sebelum menetapkan metode penyelesaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal</li>
    <li>Kekontinuan</li>
    <li>Pilihan metode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan syarat dilakukan lebih dahulu karena titik awal di daerah yang tidak memenuhi syarat menuntut kehati-hatian khusus. Di daerah yang memenuhi syarat, metode baku dapat dipakai dengan tenang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik awal, periksa kekontinuan di sekitarnya, lalu pilih metode dan catat selang jaminannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik awal pada y = 0 untuk y' = √y menuntut pemeriksaan tambahan sebelum memakai pemisahan peubah. Latihan: periksa satu titik awal pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan titik yang tidak memenuhi syarat; hanya pemeriksaannya yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke model kimia Bab 10. Sumber: Paul's Online Math Notes, *Differential Equations — Intervals of Validity*, pernyataan keberadaan dan keunikan orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai metode baku tanpa memeriksa letak titik awalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: PDB dalam Model Kimia dan Laju Reaksi</h2></summary>

<p><strong>Batas bab:</strong> Model reaksi dibatasi pada orde satu terhadap satu zat. Reaksi berantai, kesetimbangan, dan pengaruh suhu tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memakai persamaan orde satu pada proses kimia sederhana: peluruhan zat, reaksi orde satu, dan pencampuran dalam tangki.</p>

  <details>
  <summary><h3>A. Peluruhan zat orde satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan dan menyelesaikan model peluruhan zat orde satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju sebanding jumlah zat</li>
    <li>Tetapan laju</li>
    <li>Waktu paruh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada peluruhan orde satu, laju berkurangnya zat sebanding dengan jumlah zat yang tersisa. Penyelesaiannya eksponensial dengan tetapan laju negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis A' = −kA, selesaikan dengan nilai awal, lalu hitung waktu paruh dari tetapan lajunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Zat dengan waktu paruh 8 hari memberi k = 0,08664 per hari dan sisa 12,5 persen setelah 24 hari. Latihan: hitung sisa setelah 16 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peluruhan orde dua; hanya orde satu yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan solusi eksponensial Bab 3 dan menjadi model kimia pertama. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 penerapan peluruhan pada zat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai waktu paruh sebagai tetapan laju sehingga hasilnya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Reaksi orde satu dan konsentrasi sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan model orde satu pada konsentrasi zat yang bereaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsentrasi sebagai besaran</li>
    <li>Tetapan laju</li>
    <li>Waktu untuk mencapai sisa tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada reaksi orde satu, konsentrasi zat berkurang dengan laju sebanding konsentrasinya. Bentuk persamaannya sama dengan peluruhan, hanya besarannya konsentrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis C' = −kC, selesaikan, lalu cari waktu saat konsentrasi mencapai nilai yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konsentrasi awal 0,5 mol per liter dengan k = 0,1 per detik mencapai 0,25 mol per liter setelah 6,93 detik. Latihan: hitung waktu mencapai 0,1 mol per liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengaruh suhu terhadap tetapan laju; tetapan dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi penerapan kedua. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 model peluruhan dan laju perubahan besaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konsentrasi sisa bergantung pada konsentrasi awal melalui penjumlahan, bukan perkalian.</p>

  </details>

  <details>
  <summary><h3>C. Pencampuran dan konsentrasi keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konsentrasi keluaran tangki yang berubah terhadap waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa zat terlarut</li>
    <li>Volume tangki</li>
    <li>Konsentrasi sebagai hasil bagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi keluaran adalah massa zat terlarut dibagi volume tangki pada saat itu. Karena keduanya berubah, konsentrasi keluaran juga berubah meskipun konsentrasi masukan tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun model massa, selesaikan, lalu hitung konsentrasi keluaran sebagai hasil bagi massa dengan volume.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model Q' = 6 − 0,03Q dari tangki 100 liter memberi Q(10) = 14,48 gram, sehingga konsentrasinya 0,1448 gram per liter. Latihan: hitung konsentrasi pada waktu 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tangki dengan lebih dari satu masukan; satu masukan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model tangki Bab 2 dan Bab 6 serta menjadi penerapan ketiga. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh tangki dan konsentrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konsentrasi masukan sebagai konsentrasi keluaran sehingga modelnya tidak lagi bergantung pada Q.</p>

  </details>

  <details>
  <summary><h3>D. Menuju konsentrasi tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan konsentrasi tetap yang dituju model pencampuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai keseimbangan</li>
    <li>Penyelesaian Q' = 0</li>
    <li>Waktu mendekati tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi tetap tercapai ketika laju masuk sama dengan laju keluar sehingga Q tidak berubah. Nilai itu diperoleh dengan menyelesaikan persamaan laju sama dengan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis laju sama dengan nol, selesaikan untuk Q, lalu bandingkan dengan hasil model pada waktu besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q' = 6 − 0,03Q tercapai keseimbangan di Q = 200 gram, dan Q(30) = 19,25 gram masih jauh di bawahnya. Latihan: tentukan keseimbangan bila laju masuk menjadi 9 gram per menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju pendekatan keseimbangan secara formal; perbandingan nilai dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi tafsiran jangka panjang. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, model laju orde satu pada proses kimia sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keseimbangan tercapai seketika sehingga waktu prosesnya diabaikan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kesesuaian model kimia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah model kimia yang disusun masuk akal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan laju</li>
    <li>Tanda laju</li>
    <li>Nilai batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan model kimia mencakup satuan laju, tanda yang menunjukkan berkurangnya zat, dan nilai batas yang tidak melampaui jumlah zat awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satuan, periksa tanda, lalu periksa apakah jawaban melampaui batas fisisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada peluruhan, jawaban tidak boleh melebihi jumlah awal atau bernilai negatif. Latihan: periksa satu model pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan data laboratorium; pemeriksaan kewajaran yang dilakukan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke model fisika Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 penerapan peluruhan pada zat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban negatif pada besaran yang seharusnya tidak negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: PDB dalam Model Fisika: Pendinginan dan Gerak</h2></summary>

<p><strong>Batas bab:</strong> Model gerak dibatasi pada gerak satu dimensi dengan hambatan sebanding kecepatan. Gerak dua dimensi dan hambatan kuadratik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memakai persamaan orde satu pada dua gejala fisika: pendinginan benda menuju suhu lingkungan dan gerak benda dengan hambatan udara.</p>

  <details>
  <summary><h3>A. Hukum pendinginan Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan dan menyelesaikan model pendinginan Newton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih suhu terhadap lingkungan</li>
    <li>Tetapan pendinginan</li>
    <li>Nilai keseimbangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum pendinginan Newton menyatakan laju penurunan suhu sebanding dengan selisih suhu benda terhadap suhu lingkungan. Modelnya menjadi linear orde satu dengan keseimbangan di suhu lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis T' = −k(T − L), selesaikan dengan suhu awal, lalu tentukan tetapan k dari satu pengamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Benda bersuhu 90 derajat di lingkungan 20 derajat mencapai 70 derajat setelah 10 menit, memberi k = 0,03365 per menit. Latihan: hitung suhu pada menit ke-20.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pendinginan dengan suhu lingkungan yang berubah; suhu lingkungan dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model peluruhan Bab 3 dan menjadi model fisika pertama. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 hukum pendinginan Newton.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suhu benda, bukan selisih suhu, sehingga keseimbangannya bergeser ke nol.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan tetapan pendinginan dari data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tetapan pendinginan dari dua pengamatan suhu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik data</li>
    <li>Penyelesaian logaritma</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tetapan pendinginan ditentukan dari dua pengamatan suhu pada waktu berbeda. Penyelesaiannya memakai logaritma dari nisbah selisih suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis selisih suhu pada dua waktu, susun nisbahnya, ambil logaritmanya, lalu selesaikan tetapannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 90 ke 70 derajat dalam 10 menit dengan lingkungan 20 derajat diperoleh k = 0,03365 per menit. Latihan: tentukan k bila suhu mencapai 60 derajat dalam 15 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran tetapan dari banyak data; dua titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi cara menyesuaikan model dengan data. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 model pendinginan dan gerak dengan hambatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil logaritma suhu, bukan logaritma selisih suhu, sehingga tetapannya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Gerak jatuh dengan hambatan udara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan dan menyelesaikan model kecepatan benda jatuh dengan hambatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya berat</li>
    <li>Hambatan sebanding kecepatan</li>
    <li>Kecepatan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada benda jatuh dengan hambatan sebanding kecepatan, model kecepatannya adalah v' = g − (k/m)v. Kecepatannya mendekati nilai tetap yang disebut kecepatan batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis model kecepatan, selesaikan dengan kecepatan awal, lalu hitung kecepatan batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan g = 9,8, k/m = 0,5, dan kecepatan awal nol diperoleh v = 19,6(1 − e^{−0,5t}) sehingga batasnya 19,6 meter per detik. Latihan: hitung kecepatan pada t = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hambatan kuadratik; hambatan linear dipakai sebagai pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi model fisika kedua. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh benda jatuh dengan hambatan udara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kecepatan bertambah tanpa batas padahal ada kecepatan batas.</p>

  </details>

  <details>
  <summary><h3>D. Kecepatan batas dan waktu mendekatinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kecepatan batas dan waktu yang diperlukan untuk mendekatinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai batas</li>
    <li>Pendekatan eksponensial</li>
    <li>Waktu praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan batas adalah nilai kecepatan ketika percepatannya nol. Pendekatan ke nilai itu berlangsung eksponensial sehingga secara praktis tercapai setelah beberapa kali tetapan waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kecepatan batas dengan menyetel percepatan nol, lalu hitung waktu sampai kecepatan mencapai sebagian besar nilai batas itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada v = 19,6(1 − e^{−0,5t}), kecepatan mencapai 90 persen batas pada t = 4,61 detik. Latihan: hitung waktu mencapai 99 persen batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengaruh massa terhadap waktu pendekatan secara terpisah; contoh memakai satu nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi tafsiran penting. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, model pendinginan dan kecepatan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut kecepatan batas tercapai pada waktu berhingga yang pasti.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan model dengan dan tanpa hambatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil model dengan dan tanpa hambatan udara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak tanpa hambatan</li>
    <li>Selisih jangka panjang</li>
    <li>Pemilihan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa hambatan, kecepatan bertambah terus secara linear, sedangkan dengan hambatan kecepatannya mendekati batas. Pada jangka pendek keduanya hampir sama, tetapi jangka panjangnya sangat berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua model pada beberapa waktu, bandingkan hasilnya, lalu pilih model yang sesuai keadaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 10 detik model tanpa hambatan memberi 98 meter per detik, sedangkan model dengan hambatan hanya 19,5 meter per detik. Latihan: bandingkan keduanya pada t = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan model berdasarkan data; perbandingan nilai dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke solusi implisit Bab 12. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 model pendinginan dan gerak dengan hambatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model tanpa hambatan untuk benda yang jatuh lama sehingga kecepatannya ditaksir terlalu besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Solusi Implisit dan Kasus Bentuk Eksplisit Tidak Ada</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan yang dapat dipisah peubahnya. Persamaan yang menuntut fungsi khusus di luar jangkauan kalkulus dasar hanya disinggung sebagai catatan.</p>

<p><strong>Catatan:</strong> Bab ini membahas jawaban persamaan diferensial yang hanya dapat ditulis sebagai hubungan antara y dan t, tanpa y dinyatakan sendiri.</p>

  <details>
  <summary><h3>A. Kapan jawaban tinggal berbentuk implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sebab jawaban tidak dapat ditulis eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan transenden</li>
    <li>Penyelesaian tak tersedia</li>
    <li>Bentuk hubungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah pemisahan peubah dan integrasi, jawaban sering berbentuk persamaan yang tidak dapat diselesaikan untuk y dengan fungsi elementer. Dalam keadaan itu jawaban dibiarkan sebagai hubungan implisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan kedua ruas, periksa apakah y dapat dinyatakan sendiri, bila tidak biarkan bentuk implisitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y/(1 + y²) memberi ln|y| + y²/2 = t + C yang tidak dapat diselesaikan untuk y. Latihan: tentukan bentuk implisit untuk y' = y²/(1 + t²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keberadaan fungsi khusus untuk menyatakan y; bentuk implisit dianggap jawaban sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pemisahan peubah dan menjadi alasan bab ini. Sumber: Paul's Online Math Notes, *Differential Equations — Separable Equations*, solusi implisit dan penyelesaiannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menyatakan y secara eksplisit dengan manipulasi yang keliru.</p>

  </details>

  <details>
  <summary><h3>B. Menulis jawaban implisit secara rapi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menata jawaban implisit sehingga mudah diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan suku</li>
    <li>Konstanta tunggal</li>
    <li>Pemeriksaan dengan turunan implisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban implisit ditata dengan mengumpulkan suku y di satu ruas dan suku t di ruas lain, serta menggabungkan konstanta menjadi satu huruf. Setelah rapi, jawaban diperiksa dengan turunan implisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan suku, gabungkan konstanta, lalu turunkan secara implisit untuk memeriksa kebenarannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk ln|y| + y²/2 − t = C dapat diperiksa dengan menurunkan kedua ruas terhadap t. Latihan: tata dan periksa satu bentuk implisit pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan bentuk yang paling sederhana; penataan secukupnya dilakukan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kebiasaan penulisan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 penyelesaian implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua konstanta berbeda pada satu jawaban sehingga bentuknya membingungkan.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan konstanta pada jawaban implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan konstanta jawaban implisit dari syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik awal</li>
    <li>Penyelesaian konstanta</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta pada jawaban implisit ditentukan dengan memasukkan titik awal ke bentuk implisitnya, bukan ke bentuk eksplisit yang tidak tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan titik awal ke bentuk implisit, selesaikan konstantanya, lalu tulis jawaban lengkapnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk ln|y| + y²/2 − t = C dengan y(0) = 1 memberi C = 0,5. Latihan: tentukan C untuk y(0) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal yang membuat jawaban tidak terdefinisi; titik awal dianggap sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi penerapan syarat awal. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, bentuk implisit dan penafsirannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan konstanta dari bentuk eksplisit yang sebenarnya tidak ada.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan jawaban implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perilaku jawaban meskipun bentuknya implisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai pada titik tertentu</li>
    <li>Arah perubahan</li>
    <li>Batas keberlakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban implisit tetap dapat dipakai menghitung nilai y pada t tertentu secara numerik, membaca arah perubahan dari tanda turunannya, dan menentukan batas keberlakuannya dari titik singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan t yang ditanyakan, selesaikan y secara numerik bila perlu, lalu tafsirkan arah dan batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari ln|y| + y²/2 = t + 0,5 dapat ditaksir y pada t = 1 dengan penyelesaian numerik sederhana. Latihan: taksir y pada t = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode numerik secara rinci; penaksiran sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke kasus khusus Bab 13. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 pemisahan peubah pada persamaan tak linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban tidak berguna karena tidak berbentuk eksplisit.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan jawaban implisit dengan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa jawaban implisit dengan menurunkan hubungannya secara implisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan implisit</li>
    <li>Substitusi y′</li>
    <li>Penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban implisit diperiksa dengan menurunkan hubungannya terhadap t, lalu mengganti y' dengan bentuk yang diberikan persamaan asal. Bila diperoleh identitas, jawaban itu benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan hubungan secara implisit, ganti y' dengan ruas kanan persamaan, lalu sederhanakan sampai identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hubungan ln y + y²/2 = t + 0,5 diturunkan memberi y'/y + y y' = 1 sehingga y' = y/(1 + y²). Latihan: periksa satu hubungan implisit pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan implisit dari awal; pembaca dianggap sudah mengenalnya dari Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menutup Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 penyelesaian implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan hubungan tanpa mengingat bahwa y bergantung pada t sehingga suku y dianggap tetap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: PDB Tanpa Salah Satu Peubah (Kasus Khusus)</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada orde satu. Bentuk khusus pada orde dua menjadi urusan Buku 36 dan tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini membahas dua bentuk khusus yang lebih mudah diselesaikan: persamaan yang tidak memuat peubah bebas dan persamaan yang tidak memuat peubah tak bebas.</p>

  <details>
  <summary><h3>A. Persamaan yang tidak memuat peubah bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persamaan autonom dan menyelesaikannya dengan pemisahan peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk y′ = f(y)</li>
    <li>Pemisahan langsung</li>
    <li>Bentuk implisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan yang tidak memuat t berbentuk y' = f(y) sehingga dapat dipisah langsung menjadi dy/f(y) = dt. Penyelesaiannya sering berbentuk implisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali ketiadaan t, pisahkan peubah, integrasikan kedua ruas, lalu tata hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = 1 − y dapat ditulis dy/(1 − y) = dt sehingga jawabannya −ln|1 − y| = t + C. Latihan: selesaikan y' = y(2 − y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan autonom orde dua; hanya orde satu yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pemisahan peubah Bab 12 dan menjadi kasus khusus pertama. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, persamaan autonom dan penyelesaian implisitnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan t ke dalam f(y) padahal persamaan itu tidak memuatnya.</p>

  </details>

  <details>
  <summary><h3>B. Keseimbangan pada persamaan autonom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keseimbangan dan perilaku jangka panjang persamaan autonom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik f(y) = 0</li>
    <li>Tanda f</li>
    <li>Perilaku menuju atau menjauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan autonom, titik tempat f(y) = 0 memberi solusi konstan. Tanda f di antara titik itu menentukan apakah solusi bergerak menuju atau menjauh dari titik keseimbangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik nol f, bagi garis bilangan menurut titik itu, periksa tanda f, lalu simpulkan arah geraknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y(1 − y) memiliki keseimbangan di 0 dan 1; di antara keduanya f positif sehingga solusinya naik menuju 1. Latihan: tentukan arah gerak untuk y di atas 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji kestabilan formal; pemeriksaan tanda dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model logistik Bab 4 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.2 persamaan autonom dan perilakunya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap titik nol f merupakan keseimbangan stabil.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan yang tidak memuat peubah tak bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan yang tidak memuat y secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk y′ = g(t)</li>
    <li>Integrasi langsung</li>
    <li>Konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan yang tidak memuat y berbentuk y' = g(t) sehingga penyelesaiannya hanya integrasi langsung terhadap t. Konstanta ditentukan dari syarat awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali ketiadaan y, integrasikan g(t), tambahkan konstanta, lalu tentukan dari syarat awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = 3t² memberi y = t³ + C. Latihan: selesaikan y' = cos t dengan y(0) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan berbentuk y' = g(t, y') yang lebih rumit; bentuk sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kasus khusus kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 penyelesaian persamaan yang tidak memuat peubah bebas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan itu memerlukan faktor pengintegral padahal cukup integrasi langsung.</p>

  </details>

  <details>
  <summary><h3>D. Penggantian peubah untuk persamaan serupa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai penggantian peubah agar persamaan menyerupai bentuk yang sudah dikenal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi v</li>
    <li>Persamaan baru</li>
    <li>Pengembalian peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian persamaan menyerupai bentuk tertentu setelah diganti peubahnya, misalnya v = ay + bt. Setelah penggantian, persamaan menjadi terpisah dan dapat diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih penggantian, turunkan hubungannya, substitusikan, selesaikan persamaan baru, lalu kembalikan peubahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = (y + t)² menyerupai bentuk kuadrat setelah diganti v = y + t. Latihan: pilih penggantian untuk y' = (2y − t)².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas semua jenis penggantian; satu jenis dipakai sebagai contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi perluasan kasus khusus. Sumber: Paul's Online Math Notes, *Differential Equations — Substitutions*, persamaan autonom dan penggantian peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti peubah tanpa menurunkan hubungannya sehingga muncul y' yang tidak terganti.</p>

  </details>

  <details>
  <summary><h3>E. Memilih antara langsung, terpisah, dan penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih cara penyelesaian berdasarkan bentuk persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan langsung</li>
    <li>Persamaan terpisah</li>
    <li>Persamaan bersubstitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan berbentuk y' = g(t) diselesaikan langsung, bentuk terpisah diselesaikan dengan pemisahan, dan bentuk serupa diselesaikan dengan penggantian. Pilihan itu menghemat langkah yang tidak perlu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuknya, cocokkan dengan tiga kemungkinan, lalu pilih cara yang paling singkat dan periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = 3t² langsung, y' = ty terpisah, sedangkan y' = (y + t)² memerlukan penggantian. Latihan: tentukan cara untuk y' = e^{y}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang tidak dapat diselesaikan dengan ketiga cara itu; kasus tersebut disebut sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke kesalahan umum Bab 14. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.2 persamaan autonom dan perilakunya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penggantian pada persamaan yang sebenarnya cukup dipisah, lalu menambah peluang kekeliruan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan Umum Formulasi dan Penyelesaian PDB</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pemeriksaan praktis. Setiap kekeliruan ditampilkan lewat contoh yang memperlihatkan akibatnya pada jawaban.</p>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul saat memformulasikan dan menyelesaikan persamaan orde satu, beserta cara mengenalinya.</p>

  <details>
  <summary><h3>A. Salah menulis laju perubahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan penulisan laju pada formulasi model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju sebagai turunan</li>
    <li>Satuan laju</li>
    <li>Suku masuk dan keluar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim pada formulasi adalah menuliskan besaran, bukan turunannya, sebagai ruas kiri, atau mencampur satuan laju dengan satuan besaran. Akibatnya model tidak lagi menyatakan laju perubahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ruas kiri sebagai turunan, periksa satuan tiap suku, lalu periksa arah suku masuk dan keluar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis Q = 6 − 0,03Q, bukan Q' = 6 − 0,03Q, membuat model tidak lagi persamaan diferensial. Latihan: perbaiki satu model yang ruas kirinya keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan lebih dari satu besaran; satu besaran dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi model Bab 2 dan menjadi kekeliruan pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Linear Equations*, peringatan konstanta integrasi dan faktor pengintegral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan besaran sebagai ruas kiri karena terbiasa pada persamaan aljabar.</p>

  </details>

  <details>
  <summary><h3>B. Membagi peubah tanpa memeriksa pembagi nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali solusi yang hilang akibat pembagian oleh nol saat memisah peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi nol</li>
    <li>Solusi konstan yang hilang</li>
    <li>Pemeriksaan setelahnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan peubah menuntut pembagian oleh fungsi y, sehingga solusi yang membuat pembagi itu nol hilang dari jawaban umum. Solusi konstan tersebut perlu ditambahkan kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat titik tempat pembagi nol, periksa apakah titik itu solusi, lalu tambahkan bila memang solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y' = y(1 − y), pembagian oleh y(1 − y) menghilangkan solusi y ≡ 0 dan y ≡ 1. Latihan: tentukan solusi yang hilang pada y' = y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelengkapan solusi secara umum; pemeriksaan titik nol pembagi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kekeliruan kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 peringatan pembagian oleh nol saat memisah peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan solusi konstan karena hanya memakai jawaban hasil integrasi.</p>

  </details>

  <details>
  <summary><h3>C. Lupa konstanta integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat menghilangkan konstanta integrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta pada integrasi</li>
    <li>Keluarga solusi</li>
    <li>Ketidakmampuan memenuhi syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghilangkan konstanta integrasi membuat jawaban kehilangan keluarga solusinya, sehingga syarat awal tidak dapat dipenuhi. Kesalahan ini sering muncul saat mengintegralkan kedua ruas persamaan linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah jawaban masih memuat konstanta, lalu tentukan konstantanya dari syarat awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban y = 2 tanpa konstanta tidak dapat memenuhi y(0) = 1 pada model y' + 2y = 4. Latihan: tambahkan konstanta pada satu jawaban yang keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penempatan konstanta pada ruas mana; keberadaannya yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan faktor pengintegral Bab 6 dan menjadi kekeliruan ketiga. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 kekeliruan lazim pada pemeriksaan solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan konstanta hanya pada satu suku sehingga bentuk jawabannya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>D. Menerapkan syarat awal pada solusi yang salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penerapan syarat awal pada solusi homogen atau solusi parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pada solusi lengkap</li>
    <li>Solusi homogen saja</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal harus diterapkan pada solusi lengkap, bukan pada solusi homogen atau pada suku tertentu saja. Menerapkannya pada bagian solusi menghasilkan konstanta yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jawaban sudah lengkap, baru terapkan syarat awal, lalu periksa hasilnya pada persamaan asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menerapkan y(0) = 1 pada e^{−2t} saja, tanpa suku tetap 2, memberi konstanta yang salah. Latihan: perbaiki satu penerapan syarat yang keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan orde dua; kasusnya dibatasi pada orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan masalah nilai awal Bab 5 dan menjadi kekeliruan keempat. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, kesalahan umum pada penerapan syarat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada jawaban yang belum lengkap lalu menyalahkan syaratnya.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan selang berlaku jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jawaban yang dipakai di luar selang berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik singular</li>
    <li>Batas selang</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban yang memuat pecahan atau logaritma memiliki titik singular yang membatasi selang berlakunya. Memakai jawaban di luar selang itu memberi nilai yang tidak bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik singular, tentukan selang yang memuat titik awal, lalu sajikan jawaban bersama selangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jawaban y = 1/(1 − t) tidak berlaku di t = 1 sehingga nilainya tidak boleh dipakai di sana. Latihan: tentukan selang untuk satu jawaban pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perpanjangan solusi melewati titik singular; batas selang dianggap tegas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke analisis dimensi Bab 15. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 kekeliruan lazim pada pemeriksaan solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan jawaban tanpa selang lalu memakainya di luar batas yang sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Analisis Dimensi dan Kesesuaian Model PDB</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pemeriksaan satuan dasar. Penurunan besaran tak berdimensi secara lengkap tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memakai satuan sebagai alat pemeriksaan: memastikan kedua ruas sepadan, menebak satuan tetapan, dan menolak model yang suku-sukunya tidak sejenis.</p>

  <details>
  <summary><h3>A. Kesepadanan satuan pada kedua ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesepadanan satuan kedua ruas persamaan diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan ruas kiri</li>
    <li>Satuan tiap suku</li>
    <li>Penolakan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruas kiri persamaan diferensial memiliki satuan besaran dibagi satuan waktu, sehingga setiap suku di ruas kanan harus memiliki satuan yang sama. Suku yang tidak sepadan menandakan model keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan ruas kiri, tulis satuan tiap suku kanan, bandingkan, lalu tolak model yang tidak sepadan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Q' = 6 − 0,03Q, ruas kiri bersatuan gram per menit, dan suku 6 serta 0,03Q juga gram per menit. Latihan: periksa satuan model pendinginan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem satuan selain yang dipakai pada contoh; satuan dasar dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pemeriksaan satuan Bab 2 dan menjadi alat utama bab ini. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, pemeriksaan satuan pada model tangki.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku bersatuan berbeda karena angkanya dianggap cukup.</p>

  </details>

  <details>
  <summary><h3>B. Menebak satuan tetapan dari model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menebak satuan tetapan laju dari bentuk persamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapan laju</li>
    <li>Satuan waktu terbalik</li>
    <li>Tetapan pada model logistik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tetapan laju pada model eksponensial bersatuan satu per waktu, sedangkan tetapan pembatas pada model logistik bersatuan satu per besaran per waktu. Satuan itu dapat ditebak dari kesepadanan ruas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan, susun kesepadanan satuan, lalu selesaikan satuan tetapan yang belum diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y' = ky dengan y bersatuan gram, k harus bersatuan satu per detik. Latihan: tentukan satuan k pada persamaan pendinginan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tetapan yang bergantung pada beberapa besaran; satu tetapan dipakai per model.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kegunaan praktis analisis dimensi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan satuan pada model diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tetapan laju tak bersatuan sehingga hasil akhirnya tidak dapat ditafsirkan.</p>

  </details>

  <details>
  <summary><h3>C. Skala waktu dan besaran khas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan skala waktu khas dari tetapan model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebalikan tetapan</li>
    <li>Tafsiran waktu</li>
    <li>Perbandingan dengan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebalikan tetapan laju memberi skala waktu khas proses itu, yaitu waktu yang diperlukan untuk perubahan berarti. Skala waktu membantu menilai kewajaran tetapan hasil penyesuaian data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kebalikan tetapan, tafsirkan sebagai waktu perubahan berarti, lalu bandingkan dengan selang pengamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tetapan 0,03 per menit memberi skala waktu sekitar 33 menit, sedangkan waktu paruh Q terhadap keseimbangannya sekitar 23,1 menit. Latihan: tentukan skala waktu untuk tetapan 0,2 per jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas skala waktu pada model tak linear secara formal; tetapan linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi tafsiran praktis. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, pemeriksaan dimensi pada persamaan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tetapan kecil selalu berarti proses cepat tanpa menghitung kebalikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menolak model yang tidak sepadan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak model yang gagal pemeriksaan satuan sebelum menghitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan awal</li>
    <li>Penghematan kerja</li>
    <li>Perbaikan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan satuan dilakukan sebelum penyelesaian karena model yang tidak sepadan pasti salah. Penolakan awal menghemat pekerjaan dan memusatkan perhatian pada formulasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satuan, tolak model yang gagal, perbaiki formulasi, lalu periksa kembali sebelum menyelesaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model yang menambahkan laju aliran langsung ke massa zat tanpa mengalikan konsentrasi gagal pemeriksaan satuan. Latihan: perbaiki satu model yang gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model yang lolos pemeriksaan satuan namun tetap salah secara fisis; hal itu menjadi batas analisis dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi kebiasaan kerja. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, pemeriksaan satuan pada model tangki.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan model yang jelas tidak sepadan lalu membuang hasilnya setelah menghabiskan waktu.</p>

  </details>

  <details>
  <summary><h3>E. Batas analisis dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hal yang tidak dapat dipastikan oleh analisis dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesepadanan bukan kebenaran</li>
    <li>Tetapan tetap bebas</li>
    <li>Perlu data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi hanya memastikan kesepadanan satuan, bukan kebenaran model. Model yang sepadan masih dapat salah karena tetapan dan bentuk hubungannya keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satuan, lalu periksa kebenaran bentuk hubungan dengan data atau penalaran fisis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model pertumbuhan linear dan eksponensial keduanya sepadan satuannya, tetapi hanya satu yang sesuai data. Latihan: sebutkan satu model sepadan yang tetap salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji kecocokan data secara rinci; pemberian contoh yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 satuan pada model pertumbuhan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan model benar hanya karena satuannya sepadan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Formulasi dan Penyelesaian</h2></summary>

<p><strong>Batas bab:</strong> Semua soal dikerjakan dengan penyelesaian tertutup. Penyelesaian dituntut menyertakan selang berlaku dan pemeriksaan jawaban, bukan hanya rumus akhir.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan langkah formulasi, penyelesaian, dan pemeriksaan dalam rangkaian soal berjenjang, dari model langsung sampai model yang menuntut faktor pengintegral.</p>

  <details>
  <summary><h3>A. Soal pertumbuhan dan peluruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal pertumbuhan dan peluruhan berjenjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model eksponensial</li>
    <li>Penentuan tetapan</li>
    <li>Penaksiran waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal jenis ini menuntut penentuan tetapan lebih dahulu, lalu penaksiran waktu atau besaran pada waktu tertentu. Penyelesaiannya selalu menyertakan pemeriksaan nilai awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun model, tentukan tetapan dari data, hitung besaran yang ditanyakan, lalu periksa nilai awalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Populasi berlipat dua setiap 12 tahun berawal 300 mencapai 1200 setelah 24 tahun. Latihan: hitung populasi pada tahun ke-18.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan daya tampung; model eksponensial dipakai pada subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model Bab 3 dan Bab 4 dalam bentuk latihan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 soal terapan pertumbuhan dan peluruhan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan tetapan dari besaran akhir tanpa memperhatikan waktu yang bersesuaian.</p>

  </details>

  <details>
  <summary><h3>B. Soal tangki dengan volume berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal tangki yang menuntut faktor pengintegral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju masuk dan keluar berbeda</li>
    <li>Faktor bergantung waktu</li>
    <li>Konsentrasi akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangki dengan laju masuk dan keluar berbeda menuntut model linear dengan faktor pengintegral bergantung waktu. Penyelesaiannya memberi massa zat, dan konsentrasinya diperoleh dengan membagi volume.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun model, tata ke bentuk baku, susun faktor, selesaikan, lalu hitung konsentrasinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki 200 liter dengan masukan 10 gram per liter pada 5 liter per menit dan keluaran 4 liter per menit menuntut penyelesaian linear. Latihan: hitung massa zat pada menit ke-20.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tangki yang meluap; volume dianggap masih tertampung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan faktor pengintegral Bab 6 dalam bentuk latihan. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, soal campuran tangki dan populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap volume tetap sehingga faktor pengintegralnya menjadi salah.</p>

  </details>

  <details>
  <summary><h3>C. Soal nilai awal dengan syarat tak lazim</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah nilai awal dengan titik awal bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal t₀</li>
    <li>Konstanta</li>
    <li>Selang berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik awal yang bukan nol menuntut substitusi t₀, bukan nol, ke solusi umum. Kesalahan pada langkah itu membuat seluruh jawaban bergeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis solusi umum, substitusikan t₀, selesaikan konstanta, lalu tentukan selang berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Masalah y' + 2y = 4 dengan y(1) = 1 memberi y = 2 − e^{2}e^{−2t}. Latihan: hitung y(2) dari jawaban itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal di titik singular; titik awal dianggap sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan masalah nilai awal Bab 5 dalam bentuk latihan. Sumber: MIT OpenCourseWare 18.03SC, *Problem Set: First Order ODEs*, soal berjenjang formulasi dan penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan t = 0 padahal titik awalnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>D. Soal logistik dengan data terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal logistik yang hanya memberi dua keterangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya tampung</li>
    <li>Tetapan laju</li>
    <li>Penaksiran waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal logistik sering hanya memberi daya tampung dan satu pasangan data. Dari data itu tetapan laju ditentukan, lalu waktu atau populasi lain ditaksir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan K, susun penyelesaian logistik, tentukan r dari data, lalu hitung besaran yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan K = 100, populasi awal 10, dan populasi 50 pada waktu 4,39 diperoleh r = 0,5. Latihan: hitung populasi pada waktu 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran K dari data; K dianggap diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model logistik Bab 4 dalam bentuk latihan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 latihan model orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan r dari data tanpa memperhatikan titik belok sehingga nilainya keliru.</p>

  </details>

  <details>
  <summary><h3>E. Soal mandiri: memilih model untuk keterangan baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih model yang sesuai untuk keterangan yang belum pernah dijumpai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan keterangan</li>
    <li>Pemilihan model</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal mandiri menuntut pembacaan keterangan untuk menentukan apakah lajunya sebanding besaran, dibatasi daya tampung, atau bergantung pada selisih terhadap keseimbangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca keterangan, tandai kata kunci laju, pilih model, selesaikan, lalu periksa kewajaran hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keterangan tentang laju yang melambat mendekati batas menunjuk model logistik, sedangkan laju sebanding selisih suhu menunjuk model pendinginan. Latihan: pilih model untuk keterangan tentang obat yang berkurang sebanding kadarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan kunci tunggal; ketepatan alasan pemilihan yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke tinjauan terpadu Bab 17. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, soal campuran tangki dan populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model paling dikenal tanpa memeriksa kata kunci pada keterangannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tinjauan Terpadu PDB Orde Satu</h2></summary>

<p><strong>Batas bab:</strong> Tinjauan bersifat ringkasan dan tidak menambah metode baru. Rincian tiap metode tetap berada pada bab asalnya.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh gagasan Buku 35 dalam satu peta: jenis persamaan, metode yang sesuai, dan pemeriksaan yang wajib dilakukan.</p>

  <details>
  <summary><h3>A. Peta jenis persamaan dan metodenya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jenis persamaan orde satu ke metode penyelesaian yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terpisah</li>
    <li>Linear</li>
    <li>Autonom</li>
    <li>Langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan terpisah diselesaikan dengan pemisahan peubah, persamaan linear dengan faktor pengintegral, persamaan autonom dengan pemisahan dan pembacaan keseimbangan, sedangkan bentuk y' = g(t) cukup diintegralkan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bentuk persamaan, cocokkan dengan peta, pilih metode, lalu periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = ty terpisah, y' + 2y = 4 linear, dan y' = y(1 − y) autonom. Latihan: petakan empat persamaan pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah metode di luar yang telah dibahas; peta hanya merangkum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 sampai Bab 13. Sumber: Paul's Online Math Notes, *Differential Equations — First Order DE's*, ringkasan metode orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor pengintegral pada persamaan yang cukup dipisah sehingga pekerjaannya berlipat.</p>

  </details>

  <details>
  <summary><h3>B. Peta model dan besaran yang dituntaskan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan gejala nyata ke model yang telah dibahas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan dan peluruhan</li>
    <li>Pendinginan</li>
    <li>Pencampuran</li>
    <li>Gerak dengan hambatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertumbuhan dan peluruhan memakai model sebanding besaran, pendinginan memakai selisih suhu, pencampuran memakai selisih masukan dan keluaran, sedangkan gerak dengan hambatan memakai selisih gaya berat dan gaya hambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali gejalanya, tentukan bentuk lajunya, susun model, lalu selesaikan dan tafsirkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu yang menurun mendekati suhu ruang menunjuk model pendinginan dengan keseimbangan di suhu ruang. Latihan: petakan empat gejala pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gejala di luar empat kelompok itu; model lain berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3, Bab 4, dan Bab 10 sampai Bab 11. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan §4.1 sampai §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model pertumbuhan untuk gejala yang sebenarnya dibatasi daya tampung.</p>

  </details>

  <details>
  <summary><h3>C. Peta pemeriksaan wajib</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pemeriksaan wajib bagi setiap jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi</li>
    <li>Syarat awal</li>
    <li>Selang berlaku</li>
    <li>Kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban diperiksa dengan substitusi ke persamaan, pemenuhan syarat awal, penentuan selang berlaku, dan pemeriksaan kewajaran hasil terhadap model.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat pemeriksaan berurutan, catat hasilnya, lalu sajikan jawaban bersama selangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban y = 2 − e^{−2t} lolos keempat pemeriksaan untuk model y' + 2y = 4 dengan y(0) = 1. Latihan: terapkan pada satu jawaban pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum pemeriksaan solusi Bab 7 dan kesalahan umum Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), ringkasan §9.1 sampai §9.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan selang sehingga jawaban dipakai di luar batasnya.</p>

  </details>

  <details>
  <summary><h3>D. Peta kesalahan yang paling sering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan yang paling sering muncul dan gejalanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala tanda</li>
    <li>Konstanta hilang</li>
    <li>Pembagi nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda biasanya berasal dari tetapan laju atau faktor pengintegral, konstanta yang hilang berasal dari integrasi, dan solusi yang hilang berasal dari pembagian oleh nol saat memisah peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat gejala, cocokkan dengan jenis kesalahan, lalu periksa langkah yang bersangkutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban yang menurun padahal modelnya menaik menandakan kesalahan tanda pada tetapan laju. Latihan: telusuri satu gejala pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan di luar daftar itu; daftar dianggap sudah mewakili kasus lazim.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum kesalahan umum Bab 14 dan analisis dimensi Bab 15. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, peta metode dan pemeriksaan pada orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh perhitungan tanpa memusatkan pemeriksaan pada langkah yang dicurigai.</p>

  </details>

  <details>
  <summary><h3>E. Peta batas cakupan buku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas cakupan Buku 35 dan ke mana topik lanjutan berpindah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde satu</li>
    <li>Orde tinggi</li>
    <li>Sistem</li>
    <li>Teori lanjut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini membatasi diri pada orde satu. Orde tinggi dibahas pada Buku 36, sistem pada Buku 37, sedangkan metode lanjut dan persamaan diferensial parsial berada di cabang Persamaan Diferensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa orde persamaan, tentukan buku yang sesuai, lalu lanjutkan ke pembahasan di sana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + y = 0 berada di luar cakupan buku ini dan dibahas pada Buku 36. Latihan: tentukan tempat bagi satu persamaan pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas isi buku lanjutan; hanya batasnya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke jembatan Bab 18. Sumber: Paul's Online Math Notes, *Differential Equations — First Order DE's*, ringkasan metode orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan metode orde satu pada persamaan orde dua sehingga jawabannya tidak lengkap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Jembatan ke PDB Orde Lebih Tinggi dan Sistem</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar. Metode penyelesaian orde tinggi tidak diturunkan di sini, melainkan pada Buku 36.</p>

<p><strong>Catatan:</strong> Bab ini menyiapkan pembaca untuk Buku 36 dan Buku 37: menjelaskan apa yang berubah ketika orde naik, dan bagaimana satu persamaan orde dua dapat ditulis sebagai dua persamaan orde satu.</p>

  <details>
  <summary><h3>A. Apa yang berubah ketika orde naik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan pokok antara persamaan orde satu dan orde dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua konstanta</li>
    <li>Dua syarat awal</li>
    <li>Perilaku berosilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan orde dua memuat turunan kedua sehingga solusi umumnya memiliki dua konstanta dan menuntut dua syarat awal. Perilakunya dapat berosilasi, sesuatu yang tidak muncul pada orde satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa orde tertinggi, hitung jumlah konstanta, lalu tentukan jumlah syarat awal yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + y = 0 memiliki solusi umum dengan dua konstanta sehingga memerlukan y(0) dan y'(0). Latihan: tentukan jumlah syarat untuk persamaan orde tiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode penyelesaian orde dua; hanya ciri umumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup rangkaian orde satu dan membuka orde tinggi. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, hubungan orde dua dengan sistem orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi satu syarat awal pada persamaan orde dua sehingga solusinya belum tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Menuliskan persamaan orde dua sebagai sistem orde satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah satu persamaan orde dua menjadi dua persamaan orde satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah baru</li>
    <li>Hubungan turunan</li>
    <li>Sistem yang setara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan orde dua dapat ditulis sebagai sistem dua persamaan orde satu dengan menetapkan peubah baru untuk turunan pertama. Sistem itu setara dengan persamaan asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan peubah baru, tulis turunannya, susun sistemnya, lalu periksa kesetaraannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + y = 0 menjadi y' = v dan v' = −y. Latihan: ubah y'' + 2y' + y = 0 menjadi sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan sistemnya; hanya penulisan ulang yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jembatan ke Buku 37. Sumber: Paul's Online Math Notes, *Differential Equations — Second Order DE's*, pengantar orde dua dan syarat awalnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan peubah baru tanpa menuliskan turunannya sehingga sistemnya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa sistem diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keadaan yang menuntut sistem persamaan, bukan satu persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besaran yang saling terkait</li>
    <li>Model dua populasi</li>
    <li>Model mekanis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem diperlukan ketika beberapa besaran saling memengaruhi sehingga laju tiap besaran bergantung pada besaran lain. Model dua populasi dan model mekanis dengan beberapa massa termasuk keadaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jumlah besaran yang saling terkait, bila lebih dari satu susun sistem, lalu tentukan syarat awalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model pemangsa dan mangsa menuntut dua persamaan yang saling bergantung. Latihan: sebutkan satu gejala lain yang menuntut sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian sistem; hanya perlunya sistem yang dijelaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi alasan Buku 37. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.1 pengantar orde dua dan arah lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan model satu besaran pada gejala yang jelas melibatkan dua besaran.</p>

  </details>

  <details>
  <summary><h3>D. Membaca hasil orde tinggi secara kualitatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara membaca perilaku solusi orde tinggi tanpa menyelesaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai keseimbangan</li>
    <li>Arah gerak</li>
    <li>Osilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan kualitatif pada orde tinggi memakai gagasan yang sama seperti orde satu: titik keseimbangan dan arah gerak di sekitarnya. Perbedaannya, gerak dapat berputar mengelilingi keseimbangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan keseimbangan, periksa arah gerak di sekitarnya, lalu simpulkan apakah solusinya menuju, menjauh, atau berputar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dari y'' + y = 0, solusi berputar mengelilingi titik asal tanpa menuju atau menjauh. Latihan: tentukan arah putaran untuk sistem hasil Subbab B.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi keseimbangan secara formal; gambaran kualitatifnya yang diberikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pembacaan medan Bab 8 dan menjadi bekal Buku 37. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan orde lebih tinggi sebagai lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua solusi orde tinggi menuju keseimbangan seperti pada orde satu.</p>

  </details>

  <details>
  <summary><h3>E. Menyiapkan daftar pertanyaan sebelum lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar pertanyaan yang perlu dijawab sebelum mempelajari orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah syarat awal</li>
    <li>Bentuk solusi</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pertanyaan itu memuat jumlah syarat awal yang diperlukan, bentuk solusi yang diharapkan, dan cara memeriksa jawaban. Daftar tersebut memudahkan peralihan ke Buku 36.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ketiga pertanyaan, jawab dengan bekal buku ini, lalu tandai yang belum terjawab sebagai bahan Buku 36.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan tentang cara menentukan dua konstanta dijawab oleh dua syarat awal. Latihan: susun daftar untuk satu persamaan pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjawab pertanyaan orde tinggi; daftar disiapkan sebagai bekal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke studi kasus Bab 19. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, hubungan orde dua dengan sistem orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan ke orde tinggi tanpa menyadari bahwa jumlah syarat awalnya berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus: Memformulasikan dan Menyelesaikan Model Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Studi kasus dibatasi pada satu gejala pendinginan. Pola pengerjaannya dapat dipindahkan ke gejala lain, tetapi tidak dibahas sebagai prosedur umum.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu penyelesaian lengkap: dari keterangan nyata menjadi model, penyelesaian, penentuan tetapan dari data, sampai tafsiran hasil.</p>

  <details>
  <summary><h3>A. Membaca keterangan dan menetapkan besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah keterangan menjadi besaran yang jelas beserta satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besaran yang berubah</li>
    <li>Satuan</li>
    <li>Keterangan yang tidak dipakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama adalah menetapkan besaran yang berubah, satuannya, dan keterangan mana yang tidak diperlukan untuk model. Penetapan itu mencegah penggunaan data yang tidak relevan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar besaran dan satuannya, tandai keterangan yang dipakai, lalu abaikan yang tidak relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kasus pendinginan, besaran yang berubah adalah suhu benda, sedangkan suhu lingkungan menjadi tetapan. Latihan: tetapkan besaran untuk kasus serupa dengan dua benda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gejala dengan lebih dari satu besaran yang berubah; satu besaran dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 2 dan membuka studi kasus. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, pola penyelesaian masalah terapan orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan semua angka yang disebut keterangan tanpa memilah yang relevan.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun model dan asumsinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model pendinginan beserta asumsi yang mendasarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum pendinginan</li>
    <li>Suhu lingkungan tetap</li>
    <li>Pengadukan suhu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pendinginan disusun dari hukum Newton dengan asumsi suhu lingkungan tetap dan suhu benda seragam. Kedua asumsi itu menentukan batas keberlakuan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis model, tulis asumsinya, lalu tandai keadaan yang melanggar asumsi itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model T' = −0,03365(T − 20) berlaku selama suhu lingkungan tetap 20 derajat. Latihan: tentukan asumsi yang dilanggar bila ruangan dibuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pendinginan dengan suhu lingkungan berubah; asumsi tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan Bab 11. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 studi kasus pendinginan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model di luar asumsinya lalu menyimpulkan modelnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan tetapan dari data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tetapan model dari dua pengamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik data</li>
    <li>Logaritma nisbah</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tetapan pendinginan ditentukan dari dua pengamatan suhu. Nisbah selisih suhu pada dua waktu memberi persamaan eksponensial yang diselesaikan dengan logaritma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih suhu pada dua waktu, susun nisbahnya, ambil logaritma, lalu selesaikan tetapannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 90 ke 70 derajat dalam 10 menit dengan lingkungan 20 derajat diperoleh k = 0,03365 per menit. Latihan: tentukan k bila suhu mencapai 65 derajat dalam 10 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyesuaian tetapan dengan banyak data; dua titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan Bab 11. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh tangki lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil logaritma suhu, bukan selisih suhu, sehingga tetapannya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Menjawab pertanyaan yang diajukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjawab pertanyaan waktu atau suhu dari model yang sudah ditentukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu mencapai suhu</li>
    <li>Suhu pada waktu tertentu</li>
    <li>Ketelitian jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah tetapan diketahui, pertanyaan waktu dijawab dengan menyelesaikan persamaan suhu, sedangkan pertanyaan suhu dijawab dengan mensubstitusikan waktunya. Keduanya disajikan dengan ketelitian yang wajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan besaran yang ditanyakan, susun persamaannya, selesaikan, lalu sajikan dengan ketelitian yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan model itu suhu mencapai 60 derajat pada menit ke-16,6. Latihan: hitung waktu mencapai 30 derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian tetapan; nilai tetapan dianggap tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi kegunaan model. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 penyelesaian lengkap satu model.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan jawaban dengan banyak angka padahal tetapan hanya diketahui dari dua titik.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa dan menafsirkan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil model dan menafsirkannya dalam bahasa gejala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat</li>
    <li>Nilai keseimbangan</li>
    <li>Tafsiran fisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil diperiksa dengan memastikan suhu awal terpenuhi dan suhu menuju suhu lingkungan. Tafsirannya menyebutkan waktu yang diperlukan dan batas keberlakuan modelnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa suhu awal, periksa nilai keseimbangan, lalu tulis tafsiran beserta batas keberlakuannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model memberi suhu awal 90 derajat dan menuju 20 derajat, sesuai gejala pendinginan. Latihan: tafsirkan hasil untuk satu kasus pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembandingan dengan data nyata; pemeriksaan kewajaran dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menutup studi kasus. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 studi kasus pendinginan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan hasil tanpa menyebut batas keberlakuan asumsinya.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun laporan singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan singkat berisi model, tetapan, jawaban, dan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model dan asumsi</li>
    <li>Tetapan hasil hitung</li>
    <li>Jawaban dan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan memuat model beserta asumsinya, tetapan yang diperoleh, jawaban pertanyaan, dan batas keberlakuan. Susunan itu memudahkan pemeriksaan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis model dan asumsi, tetapan, jawaban, lalu batas keberlakuan beserta pemeriksaan yang dilakukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat T' = −0,03365(T − 20), suhu 55,7 derajat pada menit ke-20, dan batas suhu lingkungan tetap. Latihan: susun laporan untuk kasus pendinginan lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan format baku; empat bagian itu dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan seluruh rangkaian Buku 35. Sumber: MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, pola penyelesaian masalah terapan orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan jawaban tanpa model dan asumsinya sehingga tidak dapat diperiksa.</p>

  </details>

</details>
